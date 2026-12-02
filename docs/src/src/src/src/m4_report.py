from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Any


def build_report(evaluated_items: list[dict[str, Any]]) -> dict[str, Any]:
    """Build a structured summary report and remediation checklist."""
    high_priority = [x for x in evaluated_items if x["priority"] == "high"]
    action_items = [
        {
            "event_id": x["event_id"],
            "app_or_domain": x["app_or_domain"],
            "priority": x["priority"],
            "risk_score": x["risk_score"],
            "recommended_action": "Review tool approval, restrict scope, and set retention policy.",
        }
        for x in evaluated_items
        if x["priority"] in {"high", "medium"}
    ]

    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_events_scanned": len(evaluated_items),
        "high_priority_count": len(high_priority),
        "remediation_items": action_items,
    }


def save_report(report: dict[str, Any], output_path: str | Path) -> Path:
    """Write JSON report to disk."""
    out = Path(output_path)
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    return out
