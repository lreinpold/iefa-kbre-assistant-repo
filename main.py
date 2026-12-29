from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

from config import AppConfig
from agent.core import CliAgent
from agent.state import (
    build_stage_regression_state,
    load_state,
    state_path_for_session,
)


def _maybe_load_response_from_file(resp: str) -> str:
    """
    Convenience: if resp starts with '@' and the referenced path exists,
    load the response text from that UTF-8 file.
    Example: --response "@docs/answer.txt"
    """
    if not resp or not resp.startswith("@") or len(resp) < 2:
        return resp
    p = Path(resp[1:])
    if p.exists() and p.is_file():
        return p.read_text(encoding="utf-8")
    return resp


def _looks_mojibake(text: str) -> bool:
    # Common artifacts when UTF-8 bytes were decoded as cp1252/latin1 somewhere upstream.
    return any(tok in text for tok in ("Ã", "â‰", "â€“", "â€”", "ï¿½"))


def _try_fix_mojibake(text: str) -> str:
    """
    Best-effort fix for common Windows mojibake cases where a UTF-8 string was
    decoded as cp1252 and then passed through as Unicode (e.g., "wÃ¤hrend").
    Safe no-op if it doesn't look like mojibake or conversion fails.
    """
    if not text or not _looks_mojibake(text):
        return text
    try:
        repaired = text.encode("cp1252", errors="strict").decode("utf-8", errors="strict")
    except Exception:
        return text
    # Keep the repair only if it actually improves the typical mojibake markers.
    if _looks_mojibake(repaired):
        return text
    return repaired


def _normalize_test_mode_response(resp: str | None) -> str | None:
    if resp is None:
        return None
    resp = _maybe_load_response_from_file(resp)
    resp = _try_fix_mojibake(resp)
    return resp


def main() -> None:
    # Best-effort UTF-8 for CLI IO (esp. Windows). Avoids UnicodeEncodeError on print().
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="strict")
    except Exception:
        pass
    try:
        sys.stderr.reconfigure(encoding="utf-8", errors="strict")
    except Exception:
        pass

    parser = argparse.ArgumentParser(description="Energy Flexibility Assessment Agent (CLI)")
    parser.add_argument("--mock", action="store_true", help="Run without LLM-provider calls (deterministic question runner).")
    parser.add_argument(
        "--script",
        type=str,
        default=None,
        help="Optional path to a text file with scripted user answers (one answer per line).",
    )
    parser.add_argument(
        "--test-mode",
        action="store_true",
        help="Turn-based mode for automation: returns a single JSON object per call (keeps interactive mode as default).",
    )
    parser.add_argument(
        "--session",
        type=str,
        default=None,
        help="Session id to resume in --test-mode. If omitted, a new session is created.",
    )
    parser.add_argument(
        "--response",
        type=str,
        default=None,
        help="User response for --test-mode. If omitted, returns current pending assistant message (if any) or generates the first question.",
    )
    parser.add_argument(
        "--fork-session",
        type=str,
        default=None,
        help="Source session for an isolated stage-regression fork (test mode only).",
    )
    parser.add_argument(
        "--from-stage",
        type=str,
        default=None,
        help="First stage to rerun in a stage-regression fork.",
    )
    parser.add_argument(
        "--stop-after",
        type=str,
        default=None,
        help="Last stage included in a stage-regression fork (defaults to --from-stage).",
    )
    args = parser.parse_args()
    args.response = _normalize_test_mode_response(args.response)

    config = AppConfig()

    fork_requested = any((args.fork_session, args.from_stage, args.stop_after))
    if fork_requested and not args.test_mode:
        parser.error("Stage-regression forks are supported only with --test-mode.")
    if fork_requested and (not args.fork_session or not args.from_stage):
        parser.error("A stage-regression fork requires --fork-session and --from-stage.")
    if fork_requested and not args.session:
        parser.error("A stage-regression fork requires a new target id via --session.")
    if fork_requested and args.response is not None:
        parser.error("Start a stage-regression fork without --response.")

    if args.test_mode:
        session_id = args.session or datetime.now().strftime("%Y%m%d_%H%M%S")
        st_path = state_path_for_session(logs_dir=config.logs_dir, session_id=session_id)
        log_path = config.logs_dir / f"session_{session_id}.jsonl"
        initial_regression_state = None
        if fork_requested:
            if args.fork_session == session_id:
                parser.error("Source and target session ids must be different.")
            if st_path.exists() or log_path.exists():
                parser.error(
                    "The regression target already has state or trace data; choose a new --session id."
                )
            source_path = state_path_for_session(
                logs_dir=config.logs_dir,
                session_id=args.fork_session,
            )
            if not source_path.exists():
                parser.error(f"Source session state not found: {source_path}")
            try:
                initial_regression_state = build_stage_regression_state(
                    source_state=load_state(
                        logs_dir=config.logs_dir,
                        session_id=args.fork_session,
                    ),
                    stage_ids=tuple(stage.id for stage in config.stages),
                    source_session_id=args.fork_session,
                    from_stage_id=args.from_stage,
                    stop_after_stage_id=args.stop_after or args.from_stage,
                )
            except ValueError as exc:
                parser.error(str(exc))
        emit_session_start = not st_path.exists()

        agent = CliAgent(
            config,
            mock=args.mock,
            script_path=None,  # test-mode is non-interactive; ignore scripts
            session_id=session_id,
            log_path=log_path,
            emit_session_start=emit_session_start,
        )
        result = agent.run_test_mode(
            session_id=session_id,
            response=args.response,
            initial_regression_state=initial_regression_state,
        )
        # In test-mode we must always emit JSON; fall back to ASCII-escaped JSON if terminal can't encode.
        try:
            print(json.dumps(result, ensure_ascii=False))
        except UnicodeEncodeError:
            print(json.dumps(result, ensure_ascii=True))
        return

    # Interactive mode
    session_id = args.session or datetime.now().strftime("%Y%m%d_%H%M%S")
    st_path = state_path_for_session(logs_dir=config.logs_dir, session_id=session_id)
    emit_session_start = not st_path.exists()
    log_path = config.logs_dir / f"session_{session_id}.jsonl"

    agent = CliAgent(
        config,
        mock=args.mock,
        script_path=args.script,
        session_id=session_id,
        log_path=log_path,
        emit_session_start=emit_session_start,
    )

    if not emit_session_start:
        print(f"Resuming session: {session_id}")
        agent.state = load_state(logs_dir=config.logs_dir, session_id=session_id)
        # Ensure texts are loaded for tools
        agent._refresh_current_stage_texts()
    else:
        print(f"Starting new session: {session_id}")

    agent.run()


if __name__ == "__main__":
    main()

