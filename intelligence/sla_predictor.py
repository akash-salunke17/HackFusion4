"""
OWNER: C.  History-baseline SLA risk. NO ML training, NO accuracy claims.
Output: contracts SlaRisk.  Rules: blueprint section 3.5.
"""


def smoothed_base_rate(breaches: int, n: int, global_rate: float, k: int = 5) -> float:
    return (breaches + k * global_rate) / (n + k)


def escalation_level(age_days: float, sla_days: float, status: str, risk: float) -> str:
    if age_days >= sla_days:
        return "L2"
    if (age_days >= 0.75 * sla_days and status == "Submitted") or (risk >= 0.75 and age_days >= 0.5 * sla_days):
        return "L1"
    return "NONE"
