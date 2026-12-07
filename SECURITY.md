# Security policy

## Supported versions

Only the latest commit on `main` is supported.

## Reporting a vulnerability

Please **do not open a public issue** for a security problem.

1. Open the repository's **Security** tab.
2. Choose **Report a vulnerability** to create a private advisory.
3. Describe what you found, how to reproduce it, and what it could affect.

You can expect a first reply within about a week. This is a small hobby project
maintained in spare time, so fixes may take longer for complex issues.

## Things worth knowing

Pi Pulse is built for a trusted LAN or a Tailscale network. See the
[Security section of the README](README.md#security). In short:

- The server listens on `127.0.0.1` by default. If you open it to a network there
  is **no login** for the dashboard pages and read-only API.
- Chat is disabled on a network-reachable server until `PI_MONITOR_CHAT_TOKEN` is set.
- The chat panel talks to a local Hermes agent. Keep the default toolsets
  (`todo,memory`) unless you fully trust everyone who can reach the page, and set
  `PI_MONITOR_CHAT_TOKEN`.
- Never expose port 9130 directly to the internet.
- `data/metrics.db` holds metrics and chat transcripts. It is gitignored. Do not
  commit it, and do not attach it, or screenshots of your dashboard, to public
  issues without checking them for private details (hostnames, paths, chat text).
