# Security review

Scope: `app.py`, `index.html`, `mobile.html`, `sw.js`, `install.sh`,
`ecosystem.config.js`, CI and the Git history. Reviewed by reading the code and
by testing the running app. This is a manual review, not a penetration test or
a formal audit.

## Summary

| # | Finding | Severity | Status |
| --- | --- | --- | --- |
| 1 | Listened on all interfaces with no login by default | High | Fixed: loopback by default, start-up warning |
| 2 | Chat usable by anyone on the network when no key was set | High | Fixed: chat off on open binds without a key |
| 3 | Process command lines could expose passwords or tokens | High | Fixed: credential scrubbing |
| 4 | Chat text was passed on the command line and shown in the process list | Medium | Fixed: private temp file |
| 5 | No brute-force limit on the chat key | Medium | Fixed: 10 failures per 5 minutes per address |
| 6 | Non-ASCII chat key caused a server error in the key check | Low | Fixed: compare as bytes |
| 7 | No browser security headers | Medium | Fixed: CSP, framing, nosniff, referrer, permissions |
| 8 | Read-only API and dashboard have no login | Medium | Open by design: use a firewall, Tailscale or a proxy |
| 9 | Hermes session titles and cost figures are shown to anyone who can reach the page | Low | Open by design (same as 8) |
| 10 | Credential scrubbing is pattern-based | Low | Accepted: safety net only |

## What was checked and found fine

- **Secrets in the repository and Git history:** no tokens, keys, passwords or
  private keys. Runtime data (`data/`, `*.db`) and local screenshots are
  gitignored.
- **Injection:** all SQL uses bound parameters. No `shell=True`, `eval`, `exec`
  or unsafe deserialisation. Subprocesses use argument lists.
- **Path traversal:** files are served with `send_from_directory`; `../` paths
  return 404 (covered by a test).
- **Cross-site scripting:** server data is escaped before it is put into the
  page; the chat transcript is rendered as text.
- **CORS:** only local addresses, the Pi's own names, and origins you list are
  allowed. There is no wildcard.
- **Chat key:** compared in constant time.
- **Hermes access:** read-only to Hermes' database. Chat runs with the
  restricted toolsets `todo,memory` unless you opt in to `full`.
- **CI:** the workflow has read-only permissions.

## What to do when you deploy it

1. Keep the default `127.0.0.1` if only the Pi itself needs it.
2. To use it from a phone, bind to a Tailscale or LAN address, and allow that
   port only from that network in your firewall.
3. Set `PI_MONITOR_CHAT_TOKEN` to a long random value, for example
   `python3 -c "import secrets;print(secrets.token_urlsafe(24))"`.
4. Never expose the port to the internet without HTTPS and authentication.
5. Treat `data/` as private. It holds chat transcripts and may hold your key.
6. Do not attach dashboard screenshots to public issues without checking them
   for hostnames, paths and chat text.

## Known limits

- The dashboard has no user accounts or sessions.
- Scrubbing may miss unusual secret formats. Do not put credentials in command
  lines, and prefer environment files or a secrets manager.
- The Content-Security-Policy allows inline scripts and styles, because the
  pages are single files with no build step.
