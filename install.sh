#!/usr/bin/env bash
# Install/update Pi Pulse as a persistent PM2-managed process.
set -euo pipefail

# One-line install:  curl -fsSL https://raw.githubusercontent.com/amitbd1508/pi-pulse/main/install.sh | bash
HERE="$(cd "$(dirname "${BASH_SOURCE[0]:-$PWD/install.sh}")" && pwd)"
if [ ! -f "$HERE/app.py" ]; then
  TARGET="${PI_PULSE_DIR:-$HOME/pi-pulse}"
  command -v git >/dev/null 2>&1 || { echo "git is required." >&2; exit 1; }
  if [ -d "$TARGET/.git" ]; then git -C "$TARGET" pull --ff-only; else git clone https://github.com/amitbd1508/pi-pulse.git "$TARGET"; fi
  exec bash "$TARGET/install.sh"
fi
PY="${PYTHON:-/usr/bin/python3}"
PORT="${PI_MONITOR_PORT:-9130}"

if ! "$PY" -c "import flask, psutil" >/dev/null 2>&1; then
  echo "Missing Python dependencies. Install them with:" >&2
  echo "  sudo apt install python3-flask python3-psutil" >&2
  exit 1
fi

if ! command -v npm >/dev/null 2>&1; then
  echo "npm is required to install PM2." >&2
  exit 1
fi

if ! command -v pm2 >/dev/null 2>&1; then
  echo "Installing PM2…"
  npm install -g pm2
fi

mkdir -p "$HERE/data"

# Retire the old systemd user unit so it cannot compete for the port.
if systemctl --user is-enabled pi-monitor.service >/dev/null 2>&1 \
   || systemctl --user is-active pi-monitor.service >/dev/null 2>&1; then
  systemctl --user stop pi-monitor.service 2>/dev/null || true
  systemctl --user disable pi-monitor.service 2>/dev/null || true
  echo "Stopped and disabled the old pi-monitor.service."
fi

cd "$HERE"
# Recreate the process so changes to the watch list in ecosystem.config.js apply.
pm2 delete pi-monitor >/dev/null 2>&1 || true
pm2 start ecosystem.config.js --update-env
pm2 save

NODE_BIN="$(dirname "$(command -v pm2)")"
if systemctl is-enabled "pm2-$USER.service" >/dev/null 2>&1; then
  echo "PM2 boot service already enabled: pm2-$USER.service"
elif sudo -n true 2>/dev/null; then
  echo "Enabling PM2 boot startup…"
  sudo env "PATH=$PATH:$NODE_BIN" pm2 startup systemd -u "$USER" --hp "$HOME"
  pm2 save
else
  echo
  echo "Enable boot startup once with:"
  echo "  sudo env PATH=\$PATH:$NODE_BIN pm2 startup systemd -u $USER --hp $HOME"
  echo "  pm2 save"
fi

echo
if [ ! -f "$HERE/.env" ]; then
  cp "$HERE/.env.example" "$HERE/.env" && chmod 600 "$HERE/.env"
  echo "Created $HERE/.env (settings, git-ignored). Edit it, then: pm2 restart pi-monitor --update-env"
fi
echo "Pi Pulse: http://$(hostname):$PORT  (see PI_MONITOR_HOST in .env)"
echo "Status:   pm2 status"
echo "Logs:     pm2 logs pi-monitor"
echo "Reload:   pm2 restart pi-monitor"
