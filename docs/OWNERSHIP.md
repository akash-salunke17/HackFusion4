# Ownership: nobody edits another person's folder

| Person | Role | Folders |
|---|---|---|
| **A** | Backend | `backend/` |
| **B** | Agents | `agents/` |
| **C** | Intelligence, data, ops | `intelligence/`, `data/`, `docs/`, `deploy/`, root files |
| **D** | Frontend | `frontend/` |
| all | Contracts | `contracts/`, A drafts, frozen at Hour 3 |

Need a change in someone else's folder? Open an issue or PR and tag the owner.

## Dependencies (told early)
| # | Dependency | Needed | Until then |
|---|---|---|---|
| D1 | `contracts/` frozen | Hour 3, the one blocker | none |
| D2 | A creates vector tables for C | Hour 4 | C uses in-memory store |
| D3 | A's `policy_engine` signature to B | Hour 3 | B uses `FakeBackend` |
| D4 | B's graph calls C's rag / duplicates / sla | Hour 12 | B uses fixtures |
| D5 | History loaded and embedded | Hour 9 to 11 | C tests on a sample |
| D6 | D needs real endpoints | Hour 9 onward | MSW mocks |
