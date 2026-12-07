# Pi Pulse

**A self-hosted dashboard for your Raspberry Pi — and for Hermes.**

Pi Pulse records system and Hermes metrics into SQLite, serves a live desktop
dashboard, and ships an installable mobile app (PWA) with a chat panel that
talks to the Hermes agent on the same machine. Every chat message carries fresh
Pi telemetry, so answers are grounded in what the hardware is doing right now.

No build step, no CDN, no cloud service: Python + Flask + psutil + SQLite.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)
![PWA](https://img.shields.io/badge/mobile-installable%20PWA-2dd4bf.svg)
![Platform](https://img.shields.io/badge/platform-Raspberry%20Pi%20%7C%20Linux-lightgrey.svg)

_Screenshots are kept out of the repository because they show a private hostname and chat history._

---

## Features

### System monitoring

- CPU usage overall and per core, current frequency, load average
- SoC temperature, fan RPM, and undervoltage/throttling flags
  (`vcgencmd get_throttled`)
- Memory and swap usage, available memory
- Disk usage plus read/write throughput
- Network receive/transmit throughput
- Uptime, kernel, Pi model, hostname
- Status of `hermes-gateway`, `pironman5`, `ollama` and `docker` when present
- Top processes by CPU and memory, with text filter, sortable columns, and
  Hermes/OpenCode process tagging

### Projects panel (optional)

- Status cards for your projects, read from a JSON file you control
- "Up / down" chips for local web apps you list
- Setup in [docs/PROJECTS.md](docs/PROJECTS.md)

### Hermes monitoring

- Gateway state, PID, version, connected messaging platforms, active work
- Live sessions, total sessions, sessions started today, messages today
- Token totals, estimated cost, and per-model usage for the last 7 days
- Recent sessions with message count, tokens, cost and last activity
- Count and memory footprint of Hermes/OpenCode processes

### Chat with Hermes

- A chat panel on both the desktop dashboard and the mobile app
- Uses one dedicated Hermes session (`Pi Pulse Chat`) so conversation continues
  across messages and dashboard restarts
- Each message includes a compact, fresh telemetry block (CPU, temperature,
  fan, memory, disk, network, gateway, top processes)
- Replies stream back into a transcript stored in Pi Pulse's SQLite database
- Restricted toolset by default (`todo,memory`) — no shell, file, browser or
  network tools from an unauthenticated LAN page
- Optional shared key (`PI_MONITOR_CHAT_TOKEN`) to protect the chat endpoint

### History that survives reboots

- One sample every 5 seconds into `data/metrics.db` (SQLite, WAL mode)
- 7 days retained by default, pruned hourly
- Charts for CPU, temperature, memory and network over
  15m / 1h / 6h / 24h / 7d
- Service runs under PM2 and starts on boot

### Installable mobile app

- Dedicated full-screen UI at `/app`, not just the desktop page scaled down
- Five tabs: **Home**, **Charts**, **Processes**, **Hermes**, **Chat**
- Own icon and manifest; add it to the home screen on iOS or Android
- Remembers the server address, chat key and refresh rate on the device
- Discovers the Pi's LAN and Tailscale addresses automatically and offers them
  as one-tap presets in **Settings**
- Mobile browsers are redirected from `/` to `/app`; add `?desktop=1` to force
  the full dashboard

---

## Requirements

- A Raspberry Pi (built and tested on a **Raspberry Pi 5, 16 GB**, Debian 13
  “trixie”) or any Linux machine with `psutil`
- Python **3.9+** (tested with 3.13)
- [Flask](https://flask.palletsprojects.com/) and
  [psutil](https://github.com/giampaolo/psutil)
- **Optional:** Hermes agent installed and running on the same machine (enables
  the Hermes tab and chat)
- **Optional:** PM2 (Node.js) for a persistent service
- **Optional:** Tailscale for remote access away from home

System monitoring works without Hermes. Without Hermes, the Hermes cards show
as unavailable and the chat panel is disabled.

---

## One-line install

```bash
curl -fsSL https://raw.githubusercontent.com/amitbd1508/pi-pulse/main/install.sh | bash
```

This clones the repo to `~/pi-pulse`, starts Pi Pulse under PM2 (restarts on
crash and on reboot), and creates a private `.env` for your settings. It needs
`git`, `npm`, and `python3-flask python3-psutil`. Settings and secrets go in
`.env`, which is git-ignored; see `.env.example`.

## Quick start

```bash
git clone https://github.com/amitbd1508/pi-pulse.git
cd pi-pulse

# Debian / Raspberry Pi OS packages (recommended on a Pi):
sudo apt install python3-flask python3-psutil
python3 app.py
```

Or use a virtual environment:

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python3 app.py
```

Open:

```
http://<pi-host>:9130
```

The server binds `127.0.0.1:9130` by default (this machine only). To reach it
from a phone or another computer, set `PI_MONITOR_HOST` (see [Security](#security)
first). On first run it creates
`data/metrics.db` and begins sampling immediately.

> **Port already in use?** Set `PI_MONITOR_PORT` (see
> [Configuration](#configuration)) or stop the old process.

---

## Mobile app

Pi Pulse ships a dedicated mobile shell at:

```
http://<pi-host>:9130/app
```

Opening the normal `http://<pi-host>:9130` on a phone redirects there
automatically. Use `http://<pi-host>:9130/?desktop=1` to force the full
dashboard (the mobile app's **Open full dashboard** link does this).

### Install on iPhone / iPad

1. Open `http://<pi-host>:9130` (or the Tailscale address) in **Safari**.
2. Tap **Share** → **Add to Home Screen**.
3. Name it **Pi Pulse** and tap **Add**.

It launches full-screen from the home screen with its own icon.

### Install on Android

Open the same address in Chrome and choose **Install app** / **Add to Home
screen**. Chrome requires HTTPS for a full PWA install; over plain HTTP it still
creates a home-screen shortcut.

### Switching between LAN and Tailscale

Open **Settings** inside the mobile app. Pi Pulse asks the server for its
reachable addresses (`GET /api/addresses`) and lists them as presets:

- **Local** — the Pi's LAN IP
- **Tailscale** — its `100.x.y.z` Tailscale IP or MagicDNS name
- **Hostname** — the Pi's hostname or `.local` name

Tap a preset, then **Apply**. The choice is stored on the phone. You can also
type any reachable URL by hand. The server allows cross-origin API calls from
its own LAN/hostname/Tailscale addresses; add extra origins with
`PI_MONITOR_ALLOWED_ORIGINS`.

This is a home-screen web app (PWA), not an App Store download, so it needs no
Xcode or Apple developer account. Service-worker offline caching only activates
over HTTPS or `localhost`; live telemetry and chat still work over plain HTTP on
the LAN.

---

## Run as a persistent service (PM2)

```bash
cd pi-pulse
chmod +x install.sh
./install.sh
```

The installer:

1. Checks the Python dependencies.
2. Installs PM2 with npm if it is missing.
3. Stops and disables the old `pi-monitor.service` user unit, if present.
4. Creates the process from `ecosystem.config.js`, saves it, and enables boot
   startup when it can.

PM2 watches `app.py`, `index.html`, `mobile.html`, `manifest.webmanifest` and
`sw.js`, so saving any of them restarts the app. `data/` is ignored so the
5-second SQLite writes never trigger a restart.

```bash
pm2 status
pm2 logs pi-monitor
pm2 restart pi-monitor
pm2 stop pi-monitor
pm2 monit
```

If boot startup was not enabled automatically, PM2 prints the one-time command:

```bash
sudo env PATH=$PATH:$(dirname "$(command -v pm2)") \
  pm2 startup systemd -u "$USER" --hp "$HOME"
pm2 save
```

Using a virtual environment? Point both the installer and PM2 at it:

```bash
PYTHON="$PWD/.venv/bin/python" ./install.sh
```

---

## Configuration

Set environment variables in `ecosystem.config.js` under `env`, in a systemd
unit, or in your shell before starting the app.

| Variable | Default | Meaning |
| --- | --- | --- |
| `PI_MONITOR_HOST` | `127.0.0.1` | Bind address. Use a Tailscale or LAN address, or `0.0.0.0`, only on a network you trust |
| `PI_MONITOR_PORT` | `9130` | HTTP port |
| `SAMPLE_INTERVAL` | `5` | Seconds between samples |
| `RETENTION_DAYS` | `7` | Days of SQLite history to keep |
| `HERMES_HOME` | `~/.hermes` | Hermes data directory |
| `PI_MONITOR_CHAT_SESSION` | `Pi Pulse Chat` | Hermes session used by the chat panel |
| `PI_MONITOR_CHAT_TOOLSETS` | `todo,memory` | Toolsets pinned when the chat session is created; `none` → `todo`, `full` → no pin (unsafe) |
| `PI_MONITOR_CHAT_TIMEOUT` | `300` | Seconds to wait for one Hermes reply |
| `PI_MONITOR_CHAT_CWD` | `~` | Working directory for the Hermes chat process |
| `PI_MONITOR_CHAT_TOKEN` | *(empty)* | Require this key for `/api/chat` (sent as `X-Chat-Token`) |
| `PI_MONITOR_ALLOWED_ORIGINS` | *(empty)* | Extra CORS origins (comma-separated, e.g. `https://pi.example.com`); local/Tailscale addresses are allowed automatically |
| `PI_MONITOR_HERMES_BIN` | auto-detected | Path to the `hermes` executable |
| `PI_MONITOR_PROJECTS_FILE` | `data/projects.json` | JSON file for the Projects panel ([docs](docs/PROJECTS.md)) |
| `PI_MONITOR_LIVE_APPS` | `Pi Pulse:9130` | Apps to check, as `Name:port,Name:port` |

After editing `ecosystem.config.js`, apply the change:

```bash
pm2 restart pi-monitor --update-env
pm2 save
```

---

## HTTP API

| Endpoint | Description |
| --- | --- |
| `GET /` | Full desktop dashboard (mobile user agents redirect to `/app`) |
| `GET /app` | Installable mobile app shell |
| `GET /manifest.webmanifest` | PWA manifest |
| `GET /sw.js` | Service worker (app-shell cache) |
| `GET /api/addresses` | Reachable LAN/Tailscale/hostname base URLs |
| `GET /api/snapshot` | Current system, process, service and Hermes summary |
| `GET /api/history?minutes=60` | Bucketed time series (`15`–`10080` minutes) |
| `GET /api/hermes` | Gateway, sessions, models and process details |
| `GET /api/projects` | Projects panel data: cards, status counts, live app chips |
| `GET /api/chat` | Chat transcript, job state and chat configuration |
| `POST /api/chat` | Send `{"message": "..."}`; returns `202` and runs one Hermes turn |
| `GET /api/health` | Collector/DB health and row count |

Examples:

```bash
curl -s localhost:9130/api/health | jq
curl -s localhost:9130/api/addresses | jq
curl -s 'localhost:9130/api/history?minutes=60' | jq '.points[-3:]'
curl -s -X POST localhost:9130/api/chat \
  -H 'Content-Type: application/json' \
  -d '{"message":"What is using the most memory right now?"}'
```

If `PI_MONITOR_CHAT_TOKEN` is set, add `-H 'X-Chat-Token: <key>'`.

---

## How it works

- **Collector:** a background thread samples the system every
  `SAMPLE_INTERVAL` seconds, stores a row in SQLite (WAL mode), prunes history
  older than `RETENTION_DAYS`, and keeps the latest sample in memory for the
  API.
- **Web server:** Flask serves `index.html` and the mobile shell, plus the JSON
  API. It runs threaded and needs no separate frontend build.
- **Hermes data:** read-only access to `~/.hermes/state.db` and
  `~/.hermes/gateway_state.json`. Pi Pulse never writes to Hermes' databases.
- **Chat:** each turn runs `hermes chat` with the dedicated session and a
  telemetry preamble. One turn runs at a time; a second request gets `409`
  until the current reply finishes. The transcript lives in Pi Pulse's SQLite
  database.
- **CORS:** the API echoes an `Origin` only when its hostname is a local
  interface IP, `localhost`, the Pi's hostname (including `.local`, `.lan`,
  `.home`), or its Tailscale MagicDNS name. Add anything else with
  `PI_MONITOR_ALLOWED_ORIGINS`.

---

## Security

Pi Pulse is designed for a trusted LAN or a Tailscale network. The full review
is in [docs/SECURITY-REVIEW.md](docs/SECURITY-REVIEW.md).

- **Loopback by default.** The server listens on `127.0.0.1` only. Opening it
  to a network is your decision (`PI_MONITOR_HOST`), and then the next point
  applies.
- **There is no login for the dashboard pages and read-only API.** Anyone who
  can reach the port can see system and Hermes status. Use a firewall,
  Tailscale-only access, or a reverse proxy with authentication.
- **Chat needs a key when the server is on a network.** If you bind a
  non-loopback address and do not set `PI_MONITOR_CHAT_TOKEN`, chat is
  switched off. With a key set, wrong guesses are rate-limited (10 per 5
  minutes per address).
- **Chat is powerful.** The default toolsets (`todo,memory`) deliberately
  exclude shell, file, browser and network tools. `PI_MONITOR_CHAT_TOOLSETS=full`
  removes that guard; only use it on a trusted network, with a key.
- **Secrets are hidden.** Command lines and Hermes work items are scrubbed of
  passwords, tokens, API keys and credentials in URLs before they reach the API.
  This is pattern-based, so treat it as a safety net, not a guarantee.
- **Chat text stays out of the process list.** The prompt is passed to Hermes
  through a private temporary file, not on the command line.
- **Browser hardening.** Responses carry a Content-Security-Policy,
  `X-Frame-Options: DENY`, `nosniff`, `Referrer-Policy: no-referrer` and a
  restrictive `Permissions-Policy`.
- **Do not expose port 9130 directly to the internet.** Put HTTPS and
  authentication in front of it (reverse proxy, Cloudflare Tunnel, Tailscale
  Serve), and keep the chat key set.
- **Runtime data is private.** `data/metrics.db` contains metrics and chat
  transcripts, and `data/` may hold your chat key. It is gitignored and never
  published. Never commit it.

To report a vulnerability, see [SECURITY.md](SECURITY.md): open a private
security advisory on GitHub rather than a public issue.

---

## Troubleshooting

| Problem | Fix |
| --- | --- |
| Temperature or fan is missing | `vcgencmd` is Raspberry Pi-only; other Linux hosts show `n/a` |
| Hermes tab says unavailable | Check that `hermes` is on `PATH` (or set `PI_MONITOR_HERMES_BIN`) and `HERMES_HOME` is correct |
| Gateway shows offline while metrics work | The gateway state file is stale or missing; restart Hermes |
| Chat says busy | Only one turn runs at a time; wait for the current reply |
| Mobile app cannot reach the Pi | Use the same Wi-Fi, try the Tailscale address, and make sure the origin is allowed (add it to `PI_MONITOR_ALLOWED_ORIGINS`) |
| Install prompt does not appear | Service workers need HTTPS or `localhost`; use Add to Home Screen manually over HTTP |
| Port 9130 is in use | Stop the old process or set `PI_MONITOR_PORT` |
| Service keeps restarting | `pm2 logs pi-monitor` and check the Python traceback |

---

## Project layout

```
app.py                  collector, SQLite, Flask API and routes
index.html              full desktop dashboard (inline CSS/JS)
mobile.html             installable mobile app shell (inline CSS/JS)
manifest.webmanifest    PWA metadata and icons
sw.js                   app-shell cache for the mobile app
static/icons/           generated app icons (192–1024 px + maskable)
ecosystem.config.js     PM2 process definition (watch + autorestart)
install.sh              PM2 installer/updater
requirements.txt        Python dependencies
projects.example.json   starting point for the Projects panel
docs/PROJECTS.md        Projects panel guide
docs/SECURITY-REVIEW.md security review and hardening notes
tests/                  security regression tests (pytest)
CONTRIBUTING.md         how to contribute
CODE_OF_CONDUCT.md      community rules
SECURITY.md             how to report a vulnerability
CHANGELOG.md            what changed
.github/                CI, issue and pull request templates, Dependabot
data/metrics.db         SQLite history and chat transcript (created at runtime)
```

---

## Contributing

Issues and pull requests are welcome. Please read
[CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md)
first. Keep the project dependency-light and free of build steps. Before opening
a PR:

```bash
python3 -m py_compile app.py
node --check sw.js
```

If you change the UI, check it at both desktop and phone widths. Release notes
live in [CHANGELOG.md](CHANGELOG.md).

---

## License

[MIT](LICENSE) © 2026 Pi Pulse contributors.
