from __future__ import annotations

import errno
import json
import os
import tempfile
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional


Message = dict[str, Any]  # {"role": "...", "content": "..."} plus optional tool fields


_STATE_SAVE_ATTEMPTS = 4
_STATE_SAVE_RETRY_DELAY_SECONDS = 0.05
_RETRYABLE_STATE_SAVE_ERRNOS = {
    errno.EACCES,
    errno.EBUSY,
    errno.EINVAL,
    errno.EPERM,
}
_RETRYABLE_STATE_SAVE_WINERRORS = {
    5,   # ERROR_ACCESS_DENIED
    32,  # ERROR_SHARING_VIOLATION
    33,  # ERROR_LOCK_VIOLATION
}


@dataclass
class AgentState:
    current_stage_id: str
    current_stage_index: int

    stage_summaries: dict[str, str] = field(default_factory=dict)
    completed_stage_ids: list[str] = field(default_factory=list)

    # Persisted copy of the current stage checklist/questions text (loaded from prompts/stages/*.txt).
    # Tools can use this deterministically without parsing the system prompt.
    current_stage_questions_text: str = ""
    current_stage_requirements_text: str = ""

    # Active conversation (reset at stage transition).
    current_conversation: list[Message] = field(default_factory=list)

    # Background reasoning: pending result (injected before next model call when available).
    pending_background_reasoning: Optional[str] = None

    # Prioritization phase (after all stages are completed).
    # True once the conversation has been reinitialized with the prioritization system prompt.
    prioritization_started: bool = False
    # Last proposal produced by generate_prioritization; persist_prioritization reuses it deterministically.
    last_prioritization_proposal: Optional[str] = None

    # Optional bounded stage-regression run. A regression fork keeps only the
    # completed stages before ``regression_from_stage_id`` and stops after the
    # configured end stage instead of leaking into later stages.
    regression_source_session_id: Optional[str] = None
    regression_from_stage_id: Optional[str] = None
    regression_stop_after_stage_id: Optional[str] = None
    regression_range_complete: bool = False

    # Tool runtime handles (not serialized)
    _bg_future: Any = field(default=None, repr=False)

    def reinitialize_conversation(self, system_prompt: str) -> None:
        self.current_conversation = [{"role": "system", "content": system_prompt}]
        self.pending_background_reasoning = None
        self._bg_future = None

    def to_dict(self) -> dict[str, Any]:
        """JSON-serializable representation (excludes runtime handles)."""
        return {
            "current_stage_id": self.current_stage_id,
            "current_stage_index": self.current_stage_index,
            "stage_summaries": self.stage_summaries,
            "completed_stage_ids": self.completed_stage_ids,
            "current_stage_questions_text": self.current_stage_questions_text,
            "current_stage_requirements_text": self.current_stage_requirements_text,
            "current_conversation": self.current_conversation,
            "pending_background_reasoning": self.pending_background_reasoning,
            "prioritization_started": self.prioritization_started,
            "last_prioritization_proposal": self.last_prioritization_proposal,
            "regression_source_session_id": self.regression_source_session_id,
            "regression_from_stage_id": self.regression_from_stage_id,
            "regression_stop_after_stage_id": self.regression_stop_after_stage_id,
            "regression_range_complete": self.regression_range_complete,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "AgentState":
        state = cls(
            current_stage_id=str(data["current_stage_id"]),
            current_stage_index=int(data["current_stage_index"]),
        )
        state.stage_summaries = dict(data.get("stage_summaries") or {})
        state.completed_stage_ids = list(data.get("completed_stage_ids") or [])
        state.current_stage_questions_text = str(data.get("current_questions_text") or data.get("current_stage_questions_text") or "")
        state.current_stage_requirements_text = str(data.get("current_requirements_text") or data.get("current_stage_requirements_text") or "")
        state.current_conversation = list(data.get("current_conversation") or [])
        state.pending_background_reasoning = data.get("pending_background_reasoning")
        state.prioritization_started = bool(data.get("prioritization_started", False))
        state.last_prioritization_proposal = data.get("last_prioritization_proposal")
        state.regression_source_session_id = data.get("regression_source_session_id")
        state.regression_from_stage_id = data.get("regression_from_stage_id")
        state.regression_stop_after_stage_id = data.get("regression_stop_after_stage_id")
        state.regression_range_complete = bool(data.get("regression_range_complete", False))
        state._bg_future = None
        return state


def build_stage_regression_state(
    *,
    source_state: AgentState,
    stage_ids: tuple[str, ...],
    source_session_id: str,
    from_stage_id: str,
    stop_after_stage_id: str,
) -> AgentState:
    """Build an isolated state for rerunning a contiguous stage range.

    Only summaries and completion markers strictly before ``from_stage_id``
    are retained. The active stage, every later stage, the old conversation,
    pending reasoning, and prioritization data are deliberately discarded.
    """
    if not stage_ids:
        raise ValueError("No stages are configured.")

    try:
        from_index = stage_ids.index(from_stage_id)
    except ValueError as exc:
        raise ValueError(f"Unknown from stage: {from_stage_id}") from exc
    try:
        stop_index = stage_ids.index(stop_after_stage_id)
    except ValueError as exc:
        raise ValueError(f"Unknown stop-after stage: {stop_after_stage_id}") from exc
    if stop_index < from_index:
        raise ValueError("The stop-after stage must be the start stage or a later stage.")

    retained_ids = stage_ids[:from_index]
    source_completed = set(source_state.completed_stage_ids or [])
    missing_completed = [stage_id for stage_id in retained_ids if stage_id not in source_completed]
    missing_summaries = [
        stage_id
        for stage_id in retained_ids
        if not str((source_state.stage_summaries or {}).get(stage_id, "")).strip()
    ]
    if missing_completed or missing_summaries:
        details: list[str] = []
        if missing_completed:
            details.append("not completed: " + ", ".join(missing_completed))
        if missing_summaries:
            details.append("missing summary: " + ", ".join(missing_summaries))
        raise ValueError(
            "The source session is not a complete checkpoint before "
            f"{from_stage_id} ({'; '.join(details)})."
        )

    forked = AgentState(
        current_stage_id=from_stage_id,
        current_stage_index=from_index,
    )
    forked.stage_summaries = {
        stage_id: str(source_state.stage_summaries[stage_id])
        for stage_id in retained_ids
    }
    forked.completed_stage_ids = list(retained_ids)
    forked.regression_source_session_id = source_session_id
    forked.regression_from_stage_id = from_stage_id
    forked.regression_stop_after_stage_id = stop_after_stage_id
    return forked


def state_path_for_session(*, logs_dir: Path, session_id: str) -> Path:
    return logs_dir / f"state_{session_id}.json"


def _lock_path_for_session(*, logs_dir: Path, session_id: str) -> Path:
    return logs_dir / f"lock_{session_id}.lock"


def _pid_is_alive(pid: int) -> bool:
    """Check whether a process with the given PID is still running (cross-platform)."""
    import sys
    if sys.platform == "win32":
        import ctypes
        kernel32 = ctypes.windll.kernel32  # type: ignore[attr-defined]
        PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
        handle = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
        if handle:
            kernel32.CloseHandle(handle)
            return True
        return False
    else:
        try:
            os.kill(pid, 0)
            return True
        except (OSError, ProcessLookupError):
            return False


class SessionLock:
    """Simple file-based lock that prevents concurrent access to a session.

    Usage::

        lock = SessionLock.acquire(logs_dir=..., session_id=...)
        try:
            ...  # work with state
        finally:
            lock.release()
    """

    def __init__(self, path: Path):
        self._path = path

    @classmethod
    def acquire(cls, *, logs_dir: Path, session_id: str) -> "SessionLock":
        logs_dir.mkdir(parents=True, exist_ok=True)
        lock_file = _lock_path_for_session(logs_dir=logs_dir, session_id=session_id)

        if lock_file.exists():
            try:
                data = json.loads(lock_file.read_text(encoding="utf-8"))
                other_pid = int(data.get("pid", 0))
                lock_time = float(data.get("time", 0))
            except (json.JSONDecodeError, ValueError, OSError):
                other_pid, lock_time = 0, 0

            stale_after_seconds = 300  # 5 minutes safety net
            age = time.time() - lock_time if lock_time else float("inf")

            if other_pid and _pid_is_alive(other_pid) and age < stale_after_seconds:
                raise RuntimeError(
                    f"Session '{session_id}' is already being processed by PID {other_pid} "
                    f"(running for {age:.0f}s). Please wait for it to finish before sending "
                    f"the next request."
                )
            # Lock file is stale (process dead or too old) — reclaim it.

        lock_file.write_text(
            json.dumps({"pid": os.getpid(), "time": time.time()}),
            encoding="utf-8",
        )
        return cls(lock_file)

    def release(self) -> None:
        try:
            self._path.unlink(missing_ok=True)
        except OSError:
            pass


def save_state(*, logs_dir: Path, session_id: str, state: AgentState) -> Path:
    logs_dir.mkdir(parents=True, exist_ok=True)
    path = state_path_for_session(logs_dir=logs_dir, session_id=session_id)
    payload = json.dumps(state.to_dict(), ensure_ascii=False, indent=2)
    _write_text_atomically(path=path, payload=payload)
    return path


def _is_retryable_state_save_error(exc: OSError) -> bool:
    return (
        exc.errno in _RETRYABLE_STATE_SAVE_ERRNOS
        or getattr(exc, "winerror", None) in _RETRYABLE_STATE_SAVE_WINERRORS
    )


def _write_text_atomically(*, path: Path, payload: str) -> None:
    """Durably replace ``path`` without exposing a partially written state file."""
    last_error: OSError | None = None

    for attempt in range(_STATE_SAVE_ATTEMPTS):
        temp_path: Path | None = None
        temp_fd: int | None = None
        try:
            temp_fd, temp_name = tempfile.mkstemp(
                dir=path.parent,
                prefix=f".{path.name}.",
                suffix=".tmp",
            )
            temp_path = Path(temp_name)

            temp_file = os.fdopen(temp_fd, "w", encoding="utf-8", newline="\n")
            temp_fd = None
            with temp_file:
                temp_file.write(payload)
                temp_file.flush()
                os.fsync(temp_file.fileno())

            # The temporary file is on the same filesystem, so replacement is atomic.
            os.replace(temp_path, path)
            return
        except OSError as exc:
            last_error = exc
            is_last_attempt = attempt + 1 >= _STATE_SAVE_ATTEMPTS
            if is_last_attempt or not _is_retryable_state_save_error(exc):
                raise
            time.sleep(_STATE_SAVE_RETRY_DELAY_SECONDS * (2**attempt))
        finally:
            if temp_fd is not None:
                try:
                    os.close(temp_fd)
                except OSError:
                    pass
            if temp_path is not None:
                try:
                    temp_path.unlink(missing_ok=True)
                except OSError:
                    pass

    # The loop either returns or raises. This keeps static analyzers honest.
    if last_error is not None:
        raise last_error


def load_state(*, logs_dir: Path, session_id: str) -> AgentState:
    path = state_path_for_session(logs_dir=logs_dir, session_id=session_id)
    data = json.loads(path.read_text(encoding="utf-8"))
    return AgentState.from_dict(data)
