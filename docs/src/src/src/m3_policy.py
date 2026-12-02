from pathlib import Path
from typing import Any
import yaml


def load_policy(policy_path: str | Path) -> dict[str, Any]:
    """Load declarative YAML policy rules."""
    return yaml.safe_load(Path(policy_path).read_text(encoding="utf-8"))


def evaluate_findings(findings: list[dict[str, Any]], policy: dict[str, Any]) -> list[dict[str, Any]]:
    """Score findings from 0-100 and assign priority levels."""
    weights = policy.get("weights", {})
    w_ai = int(weights.get("unapproved_ai", 50))
    w_tag = int(weights.get("high_risk_tag", 35))
    w_ret = int(weights.get("missing_retention", 15))

    scored: list[dict[str, Any]] = []
    for item in findings:
        score = 0
        reasons: list[str] = []

        if item.get("unapproved_ai_detected"):
            score += w_ai
            reasons.append("unapproved_ai_tool")
        if item.get("high_risk_tag_detected"):
            score += w_tag
            reasons.append("high_risk_metadata_tag")
        if not item.get("has_retention_policy", False):
            score += w_ret
            reasons.append("missing_retention_policy")

        score = min(score, 100)
        if score >= 70:
            priority = "high"
        elif score >= 40:
            priority = "medium"
        else:
            priority = "low"

        scored.append(
            {
                **item,
                "risk_score": score,
                "priority": priority,
                "reasons": reasons,
            }
        )
    return scored
