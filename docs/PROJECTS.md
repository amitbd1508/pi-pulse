# Projects panel

The **Projects** section on the desktop dashboard shows what you are building
and which of your local web apps are up. It is optional: with no setup it shows
only a Pi Pulse "up" chip and "no projects found".

## 1. The projects file

Pi Pulse reads a JSON file and shows each item as a card. It never writes to it,
so you can edit it by hand, from a script, or have an agent update it.

Default location: `data/projects.json` next to `app.py`.
Change it with `PI_MONITOR_PROJECTS_FILE`.

```json
{
  "updated": "2026-12-06",
  "items": [
    {"name": "Home server backup", "status": "done",
     "note": "Nightly rsync to the NAS."},
    {"name": "Garden sensors", "status": "in_progress",
     "note": "Soldering the soil probe."},
    {"name": "Camera upgrade", "status": "todo"}
  ]
}
```

| Field | Required | Meaning |
| --- | --- | --- |
| `updated` | no | Shown next to the section heading, for example `2026-12-06` |
| `items[].name` | yes | Card title (cut off at 120 characters) |
| `items[].status` | yes | `done`, `in_progress`, `waiting`, `todo` or `blocked` |
| `items[].note` | no | One or two lines of detail (cut off at 400 characters) |

Unknown statuses are shown as plain grey badges. A copy to start from is in
[`projects.example.json`](../projects.example.json).

## 2. Live app chips

Pi Pulse checks whether a TCP port answers on `127.0.0.1` and shows a green
"up" or red "down" chip. Set the list with `PI_MONITOR_LIVE_APPS`:

```
PI_MONITOR_LIVE_APPS="Pi Pulse:9130,Grafana:3000,Jellyfin:8096"
```

Format is `Name:port`, comma-separated. Add `:https` for an HTTPS app, for
example `Voice:8443:https`. Bad entries are ignored. Each chip is a link that
opens the app on the same address you are using to view Pi Pulse (your Tailscale
name, LAN address, and so on). Below the chips, "Reach this Pi at" lists every
address Pi Pulse can be reached on. The check only
tests that something is listening on that port; it does not call the app.

## 3. API

`GET /api/projects` returns:

```json
{
  "updated": "2026-12-06",
  "items": [{"name": "...", "status": "done", "note": "..."}],
  "counts": {"done": 1, "in_progress": 1, "todo": 1},
  "live": [{"name": "Pi Pulse", "port": 9130, "up": true}]
}
```

The result is cached for 15 seconds. The page refreshes every 20 seconds.
