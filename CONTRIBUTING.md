# Contributing to Pi Pulse

Thanks for helping. Pi Pulse is deliberately small: Python, Flask, psutil and
SQLite, with plain HTML and JavaScript. Please keep it that way.

## Ground rules

- **No build step and no CDN.** Do not add a bundler, framework or external
  script. Everything must work offline on a Raspberry Pi.
- **Keep dependencies minimal.** New Python packages need a strong reason.
- **No personal data.** No hostnames, IP addresses, tokens or paths from your own
  machine in code, docs, tests or screenshots.
- **Read-only toward Hermes.** Pi Pulse must never write to Hermes' databases.
- Be kind. See the [Code of Conduct](CODE_OF_CONDUCT.md).

## Setting up

```bash
git clone https://github.com/amitbd1508/pi-pulse.git
cd pi-pulse
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python3 app.py            # http://localhost:9130/
```

The dashboard works on any Linux machine. Pi-only readings (fan, throttling,
`vcgencmd`) show as unavailable elsewhere.

## Before opening a pull request

```bash
python3 -m py_compile app.py
node --check sw.js
```

These are the same checks CI runs. Also:

1. If you changed the UI, check it at desktop **and** phone width.
2. If you added an endpoint or setting, update the README tables and, for the
   Projects panel, [docs/PROJECTS.md](docs/PROJECTS.md).
3. Add a line to [CHANGELOG.md](CHANGELOG.md) under "Unreleased".
4. Keep each pull request to one change, with a clear description.

## Reporting bugs and asking for features

Use the issue templates. For anything security-related, follow
[SECURITY.md](SECURITY.md) instead of opening an issue.

## Licence

By contributing you agree your work is released under the [MIT licence](LICENSE).
