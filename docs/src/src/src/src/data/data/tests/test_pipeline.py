from pathlib import Path
from src.m1_ingest import load_events
from src.m2_discover import discover_findings
from src.m3_policy import evaluate_findings, load_policy
from src.m4_report import build_report


def test_end_to_end_pipeline():
    base = Path(__file__).resolve().parent.parent
    policy = load_policy(base / "data" / "policy_rules.yaml")
    events = load_events(base / "data" / "sample_events.json")

    discovered = discover_findings(
        events,
        approved_ai_tools=policy["approved_ai_tools"],
        high_risk_tags=policy["high_risk_tags"],
    )
    evaluated = evaluate_findings(discovered, policy)
    report = build_report(evaluated)

    assert report["total_events_scanned"] == 2
    assert report["high_priority_count"] == 1
