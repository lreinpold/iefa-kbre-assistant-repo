from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class LogEvent:
    timestamp: str
    type: str
    stage_id: Optional[str] = None
    content: Optional[str] = None
    metadata: Optional[dict[str, Any]] = None


class JsonlLogger:
    """Append-only JSONL logger for traceability and resume."""

    def __init__(self, log_path: Path):
        self.log_path = log_path
        self.log_path.parent.mkdir(parents=True, exist_ok=True)

    def emit(self, event_type: str, *, stage_id: Optional[str] = None, content: Optional[str] = None, metadata: Optional[dict[str, Any]] = None) -> None:
        event = LogEvent(
            timestamp=_utc_now_iso(),
            type=event_type,
            stage_id=stage_id,
            content=content,
            metadata=metadata or {},
        )
        with self.log_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(asdict(event), ensure_ascii=False) + "\n")

