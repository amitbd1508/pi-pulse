// PM2 process definition for Pi Pulse.
// Start:   pm2 start ecosystem.config.js
// Restart: pm2 restart pi-monitor
// Logs:    pm2 logs pi-monitor
// Watch:   changes to the app's own files restart the server automatically.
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
      },
    },
  ],
};
