# Changelog

All notable changes are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added
- Projects panel on the desktop dashboard: status cards from a JSON file and
  "up/down" chips for local apps. New `GET /api/projects`.
- Settings `PI_MONITOR_PROJECTS_FILE` and `PI_MONITOR_LIVE_APPS`.
- `projects.example.json`, `docs/PROJECTS.md`, `CONTRIBUTING.md`,
  `CODE_OF_CONDUCT.md`, `SECURITY.md`, issue and pull request templates.

## [0.1.0]

### Added
- Live system dashboard (CPU, temperature, memory, network, processes).
- Hermes gateway, session and token monitoring.
- Chat with Hermes, with live telemetry in every message.
- Installable mobile app (PWA) and 7-day SQLite history.
- PM2 installer and CI checks.
