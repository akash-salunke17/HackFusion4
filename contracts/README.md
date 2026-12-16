# contracts/ (FROZEN at Hour 3)

Shared by all four people. **Nobody changes these alone.** After Hour 3 a change needs all four to agree
and a note in `docs/decisions.md`.

- `schemas/`  JSON Schemas (draft-07). Source of truth for shapes.
- `fixtures/` One valid sample per schema, plus `GraphOutput.sensitive.json` for Scenario 2.
- `openapi.yaml` API skeleton. A expands it, then `backend/` exports the live spec and it is frozen.

Validate everything: `python contracts/validate.py`
