"""
OWNER: B.  All LLM calls go through here. LLM_PROVIDER = gemini | groq | mock.
mock returns canned JSON from contracts/fixtures so A, C, D never need API keys.
Fallback chain: primary x2 retries -> groq -> rule-based + HUMAN_REVIEW.
"""
import json
import os
import pathlib

FIX = pathlib.Path(__file__).resolve().parent.parent / "contracts" / "fixtures"


def extract_draft(text: str, language_hint: str | None = None) -> dict:
    provider = os.getenv("LLM_PROVIDER", "mock")
    if provider == "mock":
        return json.loads((FIX / "IntakeDraft.json").read_text(encoding="utf-8"))
    raise NotImplementedError("TODO(B): gemini / groq providers")
