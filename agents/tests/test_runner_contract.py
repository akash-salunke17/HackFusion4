import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from agents.runner import run_processing

ROOT = pathlib.Path(__file__).resolve().parents[2]


def test_runner_returns_graph_output_shape():
    gi = json.loads((ROOT / "contracts/fixtures/GraphInput.json").read_text(encoding="utf-8"))
    out = run_processing(gi)
    assert out["grievance_id"] == gi["grievance_id"]
    assert out["outcome"] in {"ASSIGNED", "PENDING_REVIEW", "NEEDS_INFO", "FAILED"}
