import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from intelligence.sla_predictor import escalation_level, smoothed_base_rate
from intelligence.priority import priority_score


def test_breached_is_l2():
    assert escalation_level(6, 5, "In Progress", 0.1) == "L2"


def test_l1_at_75_percent_still_submitted():
    assert escalation_level(4, 5, "Submitted", 0.1) == "L1"


def test_smoothing_small_sample():
    assert round(smoothed_base_rate(0, 4, 0.65), 3) == round((0 + 5 * 0.65) / 9, 3)


def test_priority_never_lowers():
    _, b = priority_score("CRITICAL", 0, 0, 0)
    assert b == "CRITICAL"
