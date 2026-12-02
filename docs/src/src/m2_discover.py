from typing import Any


def discover_findings(events: list[dict[str, Any]], approved_ai_tools: list[str], high_risk_tags: list[str]) -> list[dict[str, Any]]:
    """Identify unapproved AI domains and high-risk data tags from metadata."""
    approved_set = {tool.lower() for tool in approved_ai_tools}
    risky_tag_set = {tag.lower() for tag in high_risk_tags}

    findings: list[dict[str, Any]] = []
    for event in events:
        domain = event["app_or_domain"]
        tag = event["scope_or_tag"]
        is_unapproved_ai = ("ai" in domain) and (domain not in approved_set)
        is_high_risk_tag = tag in risky_tag_set

        findings.append(
            {
                **event,
                "unapproved_ai_detected": is_unapproved_ai,
                "high_risk_tag_detected": is_high_risk_tag,
            }
        )
    return findings
