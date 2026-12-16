from app.services.policy_engine import decide_gate, combine_sensitivity, confidence
from app.services.status_machine import can_transition


def test_sensitive_never_auto():
    g = decide_gate(sensitive=True, identity_hiding=True, confidence_value=0.99, category_known=True, llm_available=True, priority="CRITICAL")
    assert g.route == "SENSITIVE_REVIEW"


def test_llm_cannot_lower_sensitivity():
    s, src = combine_sensitivity(category_flag=True, keyword_hit=False, llm_signal=False)
    assert s and src == ["category"]


def test_low_confidence_goes_human():
    g = decide_gate(sensitive=False, identity_hiding=False, confidence_value=0.5, category_known=True, llm_available=True, priority="HIGH")
    assert g.route == "HUMAN_REVIEW"


def test_critical_flagged_not_resolved():
    g = decide_gate(sensitive=False, identity_hiding=False, confidence_value=0.9, category_known=True, llm_available=True, priority="CRITICAL")
    assert g.route == "AUTO_ASSIGN_AND_FLAG"


def test_confidence_formula():
    assert confidence(0.8, 0.6, 1.0) == round(0.4 + 0.21 + 0.15, 3)


def test_no_rejected_status():
    assert not can_transition("Submitted", "Rejected")
    assert can_transition("Resolved", "In Progress")
