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
- 2026-12-07: Task manager = Vikunja (Docker, `~/vikunja`, port 9131, outside repo, secrets not in git). Header "Tasks ↗" link in index.html. Agent CLI: pipulse profile skill `vikunja-tasks`.
- 2026-12-09: PRs #6-#8 merged; no PR pending. Added `tests/test_formatters.py` (unit tests for `_fmt_bytes`/`_fmt_duration`) on `pipulse-cto/format-helper-tests`. Tests-only, no runtime change.
- 2026-12-12: PRs #9-#11 merged; none pending. `main` had 17 tests passing after repairing the git-ignored `.venv-test` (missing pygments/packaging; fixed with `pip install -r requirements.txt pytest`). `pm2` is not on the cron PATH: use `export PATH=$PATH:~/.nvm/versions/node/v24.21.0/bin`. pm2 had an empty process list (pi-monitor not running, :9130 down); restored with `pm2 start ecosystem.config.js`. Docs-only PR.
- 2026-12-15: Apps menu in header with Travel OS link; Pi Pulse serves the built Travel OS app at /travel/ (env TRAVEL_OS_DIST, default ~/travel-os/frontend/dist/travel-os-app/browser, built with --base-href /travel/). Branch pipulse-cto/travel-os-menu.
- 2026-12-18: PRs #12-#13 merged; none pending. 23 tests pass on main (a70db16). pm2 process list was empty again (pi-monitor missing, :9130 down); restored with `pm2 start ecosystem.config.js` + `pm2 save`. Likely cause: pm2 daemon reset/reboot without startup hook; owner may want `pm2 startup`. Docs-only PR.
