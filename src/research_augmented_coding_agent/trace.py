"""JSONL trace logging for agent execution."""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any


class JsonlTraceLogger:
    """Append-only JSONL trace logger."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def log(self, event_type: str, payload: dict[str, Any]) -> None:
        """Write one event record."""
        record = {
            "ts": time.time(),
            "event_type": event_type,
            **payload,
        }
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")

