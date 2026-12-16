"""
OWNER: B.  Public entry points A calls. Stub returns fixtures so A can wire /grievances at Hour 3.
Contract: contracts/schemas/GraphInput|GraphOutput. Must ALWAYS return a valid GraphOutput, even on failure.
"""
import json
import pathlib

FIX = pathlib.Path(__file__).resolve().parent.parent / "contracts" / "fixtures"


def run_processing(graph_input: dict) -> dict:
    out = json.loads((FIX / "GraphOutput.json").read_text(encoding="utf-8"))
    out["grievance_id"] = graph_input["grievance_id"]
    return out


def resume_review(grievance_id: str, decision: dict) -> dict:
    out = json.loads((FIX / "GraphOutput.json").read_text(encoding="utf-8"))
    out["grievance_id"] = grievance_id
    return out


def run_intake_turn(turn: dict) -> dict:
    return json.loads((FIX / "IntakeDraft.json").read_text(encoding="utf-8"))
