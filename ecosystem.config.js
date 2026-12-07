// PM2 process definition for Pi Pulse.
// Start:   pm2 start ecosystem.config.js
// Restart: pm2 restart pi-monitor
// Logs:    pm2 logs pi-monitor
// Watch:   changes to the app's own files restart the server automatically.
// Settings live in an optional, git-ignored `.env` file next to this one
// (KEY=value per line, e.g. PI_MONITOR_HOST, PI_MONITOR_CHAT_TOKEN). Put secrets
// there, never in this file. See .env.example.
const fs = require("fs");
const path = require("path");
const fileEnv = {};
try {
  for (const line of fs.readFileSync(path.join(__dirname, ".env"), "utf8").split("\n")) {
    const m = line.match(/^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*?)\s*$/);
    if (m && !line.trim().startsWith("#")) fileEnv[m[1]] = m[2].replace(/^(['"])(.*)\1$/, "$2");
  }
} catch (e) { /* no .env file: use defaults */ }

module.exports = {
  apps: [
    {
      name: "pi-monitor",
      script: "app.py",
      interpreter: process.env.PYTHON || "python3",
      cwd: __dirname,
      watch: ["app.py", "index.html", "mobile.html", "manifest.webmanifest", "sw.js"],
      ignore_watch: ["data", "__pycache__", "*.pyc", "*.db", "*.db-*"],
      watch_delay: 500,
      autorestart: true,
      restart_delay: 1000,
      max_restarts: 20,
      time: true,
      env: {
        PYTHONUNBUFFERED: "1",
        ...fileEnv,
      },
    },
  ],
};
