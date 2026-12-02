import json
from pathlib import Path
from typing import Any


REQUIRED_FIELDS = {"event_id", "timestamp", "actor_role", "app_or_domain", "scope_or_tag"}


def load_events(file_path: str | Path) -> list[dict[str, Any]]:
    """Load and normalize workspace metadata events without raw payloads."""
    path = Path(file_path)
    raw_events = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw_events, list):
        raise ValueError("Metadata input must be a JSON list of event objects.")

    normalized: list[dict[str, Any]] = []
    for item in raw_events:
        missing = REQUIRED_FIELDS - set(item.keys())
        if missing:
            raise ValueError(f"Missing required metadata fields: {sorted(missing)}")

        normalized.append(
            {
                "event_id": str(item["event_id"]).strip(),
                "timestamp": str(item["timestamp"]).strip(),
                "actor_role": str(item["actor_role"]).strip().lower(),
                "app_or_domain": str(item["app_or_domain"]).strip().lower(),
                "scope_or_tag": str(item["scope_or_tag"]).strip().lower(),
                "has_retention_policy": bool(item.get("has_retention_policy", False)),
            }
        )
    return normalized
