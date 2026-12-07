# Changelog

All notable changes are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added
- One-line installer and a git-ignored `.env` file (`.env.example`) for settings and secrets.

### Security
- The server now listens on `127.0.0.1` by default (was `0.0.0.0`).
- Chat is disabled on a network-reachable server unless `PI_MONITOR_CHAT_TOKEN`
  is set. Wrong keys are rate-limited and compared as bytes (non-ASCII keys no
  longer raise an error).
- Command lines and Hermes work items are scrubbed of credentials.
- Chat prompts go to Hermes via a private temp file instead of the command line,
  so they no longer appear in the process list.
- Added CSP, `X-Frame-Options`, `nosniff`, `Referrer-Policy`,
  `Permissions-Policy` and `Cross-Origin-Resource-Policy` headers.
- Added security regression tests and a start-up warning for open binds.

### Added
- Projects panel on the desktop dashboard: status cards from a JSON file and
  "up/down" chips for local apps. New `GET /api/projects`.
- Settings `PI_MONITOR_PROJECTS_FILE` and `PI_MONITOR_LIVE_APPS` (optional `:https`).
- Projects panel app chips are links, and a "Reach this Pi at" row lists every address (LAN, Tailscale, Tailscale DNS name).
- `projects.example.json`, `docs/PROJECTS.md`, `CONTRIBUTING.md`,
  `CODE_OF_CONDUCT.md`, `SECURITY.md`, issue and pull request templates.

## [0.1.0]

### Added
- Live system dashboard (CPU, temperature, memory, network, processes).
- Hermes gateway, session and token monitoring.
- Chat with Hermes, with live telemetry in every message.
- Installable mobile app (PWA) and 7-day SQLite history.
- PM2 installer and CI checks.
