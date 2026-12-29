import json
import sys
import os
from pathlib import Path
from datetime import datetime
from typing import Optional, Tuple

def format_timestamp(ts_str):
    try:
        # Parse the timestamp. 
        # The logs use ISO format with +00:00 or Z
        dt = datetime.fromisoformat(ts_str.replace('Z', '+00:00'))
        
        # Convert to local time to match the "Generated on" header and user expectation
        local_dt = dt.astimezone() 
        return local_dt.strftime('%H:%M:%S')
    except:
        return ts_str

def escape_md(text):
    if not text:
        return ""
    # Escape pipe for table
    return text.replace('|', '\\|').replace('\n', '<br>')

def log_to_markdown(jsonl_path):
    jsonl_path = Path(jsonl_path)
    if not jsonl_path.exists():
        print(f"Error: {jsonl_path} not found.")
        return

    md_path = jsonl_path.with_suffix('.md')
    
    events = []
    with open(jsonl_path, 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip():
                events.append(json.loads(line))

    # Header
    md_lines = [
        f"# Log Analysis: {jsonl_path.name}",
        f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n",
        "| Time | Stage | USER | ASSISTANT | TOOL CALL | TOOL RESULT |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |"
    ]

    for ev in events:
        etype = ev.get('type')
        time = format_timestamp(ev.get('timestamp', ''))
        stage = ev.get('stage_id') or "-"
        content = ev.get('content') or ""
        metadata = ev.get('metadata') or {}

        # Default empty columns
        cols = {
            "user": "",
            "assistant": "",
            "tool_call": "",
            "tool_result": ""
        }

        if etype == "user_message":
            cols["user"] = escape_md(content)
        elif etype == "assistant_message":
            cols["assistant"] = escape_md(content)
        elif etype == "background_reasoning_injected":
            # Show injected reasoning in a special block
            cols["assistant"] = f"🧠 **[INJECTED REASONING]**<br><pre>{escape_md(content)}</pre>"
        elif etype == "tool_call":
            tool_name = metadata.get('tool', 'unknown')
            args = json.dumps(metadata.get('args', {}), ensure_ascii=False)
            cols["tool_call"] = f"🛠️ **{tool_name}**<br>`{escape_md(args)}`"
        elif etype == "tool_result":
            tool_name = metadata.get('tool', 'unknown')
            cols["tool_result"] = f"✅ **{tool_name}**:<br>{escape_md(content)}"

        elif etype == "openai_error":
            cols["assistant"] = f"❌ **ERROR**:<br>{escape_md(content)}"
        elif etype == "stage_transition":
            cols["assistant"] = f"🔄 **Transition to {stage}**"
        else:
            # Skip noise types for the table
            continue

        md_lines.append(f"| {time} | {stage} | {cols['user']} | {cols['assistant']} | {cols['tool_call']} | {cols['tool_result']} |")

    with open(md_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(md_lines))
    
    print(f"Markdown log created: {md_path}")

def _try_parse_event_timestamp(path: Path) -> Optional[datetime]:
    """
    Best-effort: parse the timestamp of the first event in a JSONL file.
    This avoids relying on filename conventions (some sessions use custom IDs).
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                if not line.strip():
                    continue
                ev = json.loads(line)
                ts = ev.get("timestamp")
                if not ts:
                    return None
                return datetime.fromisoformat(ts.replace("Z", "+00:00"))
    except Exception:
        return None
    return None

def get_latest_log(log_dir: Path) -> Optional[Path]:
    """
    Find the latest session log.
    Prefer the first-event timestamp inside the JSONL; fall back to file mtime.
    """
    files = list(log_dir.glob("session_*.jsonl"))
    if not files:
        return None

    def sort_key(p: Path) -> Tuple[int, float]:
        dt = _try_parse_event_timestamp(p)
        if dt is not None:
            return (1, dt.timestamp())
        return (0, p.stat().st_mtime)

    return max(files, key=sort_key)

if __name__ == "__main__":
    log_dir = Path("logs_v2")
    
    if len(sys.argv) < 2:
        # Case 1: No argument - find latest by filename timestamp
        if not log_dir.exists():
            print(f"Error: Directory {log_dir} not found.")
            sys.exit(1)
        
        latest = get_latest_log(log_dir)
        if latest:
            print(f"No argument provided. Using latest session: {latest.name}")
            log_to_markdown(latest)
        else:
            print("No log files found in logs_v2/")
    else:
        arg = sys.argv[1]
        arg_path = Path(arg)
        
        if arg_path.exists():
            # Case 2: Argument is a valid path
            log_to_markdown(arg_path)
        else:
            # Case 3: Argument might be a session ID (e.g. 20260126_132215)
            # Try to find logs_v2/session_{arg}.jsonl
            potential_path = log_dir / f"session_{arg}.jsonl"
            if potential_path.exists():
                log_to_markdown(potential_path)
            else:
                print(f"Error: Could not find log file for '{arg}'.")
                print(f"Tried path: {arg}")
                print(f"Tried session ID: {potential_path}")
                sys.exit(1)

