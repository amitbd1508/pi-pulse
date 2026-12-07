# Pi Pulse development memory

Persistent notes for the autonomous CTO agent. Keep entries short and dated.

## Environment
- Repo: `~/pi-pulse`, remote `amitbd1508/pi-pulse`, base branch `main`.
- Service: PM2 app `pi-monitor` (see `ecosystem.config.js`), port 9130.
- Tests: `.venv-test/bin/python -m pytest -q` (venv is git-ignored; requirements + pytest).
- GitHub: `gh` authenticated as `amitbd1508`.

## Workflow rules
- Never push to `main` directly. Work on `pipulse-cto/<topic>` branches and open a PR.
- Do not merge PRs. The owner approves and merges.
- Run the full test suite before every push.
- Do not change secrets: `.env` and `data/chat-token.txt` stay untouched.

## Log
- 2026-12-07: Baseline verified: 11 tests pass on `main` (3222720). Dev-memory doc added on branch `pipulse-cto/dev-memory`.
