"""OWNER: A. Valid status transitions. There is NO 'Rejected' status (hard rule 2)."""
STATUSES = ("Submitted", "In Progress", "Resolved", "Closed")

ALLOWED = {
    "Submitted": {"In Progress"},
    "In Progress": {"Resolved"},
    "Resolved": {"Closed", "In Progress"},   # In Progress = citizen dispute
    "Closed": {"In Progress"},               # dispute after close
}


def can_transition(frm: str, to: str) -> bool:
    return to in ALLOWED.get(frm, set())


def check_close_by_ai(*, sensitive: bool, priority: str, actor: str) -> None:
    """Hard rule 1: AI never closes a sensitive case; never closes alone at all."""
    if actor == "AI_SYSTEM":
        raise PermissionError("POLICY_VIOLATION: AI cannot close a grievance; citizen confirmation or officer required")
