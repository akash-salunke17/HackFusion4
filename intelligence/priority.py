"""OWNER: C.  Priority score. Complaint COUNT is never an input (hard rule 7). Can raise, never lower."""
BASE = {"LOW": 25, "MEDIUM": 45, "HIGH": 65, "CRITICAL": 90}
ORDER = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]


def band(score: int) -> str:
    return "CRITICAL" if score >= 85 else "HIGH" if score >= 65 else "MEDIUM" if score >= 40 else "LOW"


def priority_score(default_priority: str, severity: int, urgency: int, population: int) -> tuple[int, str]:
    score = min(100, BASE[default_priority] + severity + urgency + population)
    b = band(score)
    if ORDER.index(b) < ORDER.index(default_priority):
        b = default_priority
    return score, b
