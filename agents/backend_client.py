"""
OWNER: B.  The ONLY way agents reach the backend. Develop solo against FakeBackend.
Real implementation (calls backend services in-process) is wired at the Hour 9 checkpoint.
"""
import json
import pathlib
from typing import Protocol

FIX = pathlib.Path(__file__).resolve().parent.parent / "contracts" / "fixtures"


class BackendClient(Protocol):
    def get_category(self, category_id: str) -> dict: ...
    def evaluate_policy(self, *, category_id: str, keyword_hit: bool, llm_signal: bool, confidence: float) -> dict: ...
    def assign_department(self, grievance_id: str, department_id: str, reason: str) -> dict: ...
    def create_work_order(self, grievance_id: str, title: str, instructions: str) -> dict: ...
    def send_notification(self, grievance_id: str, template_key: str) -> dict: ...
    def write_audit(self, record: dict) -> None: ...


class FakeBackend:
    """In-memory stand-in. Returns fixtures so B never waits on A."""

    def __init__(self):
        self.audit: list[dict] = []

    def get_category(self, category_id):
        return {"category_id": category_id, "department_id": "D001", "sla_days": 5, "sensitive": category_id in {"C010", "C017", "C018", "C026", "C030"}}

    def evaluate_policy(self, **kw):
        return json.loads((FIX / "PolicyDecision.json").read_text(encoding="utf-8"))

    def assign_department(self, grievance_id, department_id, reason):
        return {"result": "ok"}

    def create_work_order(self, grievance_id, title, instructions):
        return {"wo_no": "WO-FAKE-1", "result": "ok"}

    def send_notification(self, grievance_id, template_key):
        return {"result": "ok"}

    def write_audit(self, record):
        self.audit.append(record)
