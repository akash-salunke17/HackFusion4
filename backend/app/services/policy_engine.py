"""
OWNER: A.  SINGLE SOURCE OF TRUTH for sensitivity and gate rules.
agents/policy/ must call this, never re-implement it.
Rules: blueprint section 3.2. Gate: first match wins.
"""
from dataclasses import dataclass

AUTO_ASSIGN = "AUTO_ASSIGN"
AUTO_ASSIGN_AND_FLAG = "AUTO_ASSIGN_AND_FLAG"
HUMAN_REVIEW = "HUMAN_REVIEW"
SENSITIVE_REVIEW = "SENSITIVE_REVIEW"


@dataclass(frozen=True)
class Gate:
    route: str
    rule_applied: str


def combine_sensitivity(category_flag: bool, keyword_hit: bool, llm_signal: bool) -> tuple[bool, list[str]]:
    """One-way ratchet: any source can raise it, no agent can lower it."""
    sources = [n for n, v in (("category", category_flag), ("keyword", keyword_hit), ("llm", llm_signal)) if v]
    return bool(sources), sources


def confidence(llm_self: float, retrieval_agreement: float, keyword_match: float) -> float:
    """Heuristic, not a probability. Missing components count as 0."""
    return round(0.50 * (llm_self or 0) + 0.35 * (retrieval_agreement or 0) + 0.15 * (keyword_match or 0), 3)


def decide_gate(*, sensitive: bool, identity_hiding: bool, confidence_value: float, category_known: bool,
                llm_available: bool, priority: str, threshold: float = 0.70) -> Gate:
    if sensitive or identity_hiding:
        return Gate(SENSITIVE_REVIEW, "GATE_SENSITIVE_REVIEW")
    if (not category_known) or (not llm_available) or confidence_value < threshold:
        return Gate(HUMAN_REVIEW, "GATE_HUMAN_REVIEW")
    if priority == "CRITICAL":
        return Gate(AUTO_ASSIGN_AND_FLAG, "GATE_AUTO_ASSIGN_AND_FLAG")
    return Gate(AUTO_ASSIGN, "GATE_AUTO_ASSIGN")
