# paceradar

Private backup of the PaceRadar service that runs on the home server
(NUC, `/home/avanek/pace-radar`, OpenRC service `pace-radar`, port 8456).
A persistent, ad-free target-car speed tracker served over Tailscale
HTTPS. Built by AGY on December 3, 2026.

## Files

- `server.py` — the Python service (serves the page and the speed API)
- `index.html` — the single-page web UI
- `pace-radar.initd` — the OpenRC service definition (installed at
  `/etc/init.d/pace-radar` on the server)

## NOT in this repo (by design)

- `server.log`, `server-error.log` — runtime logs; they live only on the
  server.

## Audit note

Both code files were scanned for embedded credentials before pushing
(Dec 5, 2026): none found — the service uses no API keys, tokens, or
config files. Production code on the server remains the source of truth;
this repo is a safety copy, not a deploy source.
