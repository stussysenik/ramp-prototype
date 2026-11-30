# Ramp Prototype — Constrained Commitment Shell

A single-file FastHTML prototype of the constrained commitment shell mock, with scandinavian design and mock protocol. Enables experimentation and contribution paths toward a personal codebase.

## Quick Start

```bash
# 1. Install dependencies
pip install fasthtml uvicorn

# 2. Run the server
cd /data/ramp-prototype
python3 -m uvicorn app:app --host 127.0.0.1 --port 8099

# 3. Open in browser
open http://127.0.0.1:8099/
```

## Prototype URL

`http://127.0.0.1:8099/` — renders a constrained commitment shell with:

- **Rail** with view switches (Promises, Destinations, Checkpoints, Frameworks, Log)
- **Work area** showing promises table, constrained to destinations
- **Inspector panel** with next action, why, framework, horizon/energy segments
- **Shell** with command prompt (commands: `help`, `next`, `show`, `hold <id>`, `frame <name>`, `clear`, `take`)
- **Take it** button to claim a promise
- **Status bar** with slot counts

## Mock Protocol

Commands (append to the `out` region, mutate state):

| Command | Effect |
|---|---|
| `help` | Shows available commands |
| `next` | Move to next promise checkpoint |
| `show <view>` | Switch rail view (promises/destinations/checkpoints/frameworks/log) |
| `hold <id>` | Hold a promise (p01, p02, etc.) |
| `frame <name>` | Apply "smallest step" framing |
| `clear` | Clear the output/log |
| `take` | Take/claim the current promise |

## Design

- **Monochrome alpha ladder** — surface values over hairlines
- **Inter + mono** type system, 11/12/14px chrome, 8px gutters
- **Sentence case** labels, no emoji, no text shadows
- **Selection** 9% wash + ink marker
- **60/30/10 split** — 60% work area, 30% controls, 10% panel

## Git

Initialized git repo. Commit history tracks changes.

```bash
# Check status
git status

# View recent changes
git log --oneline -5

# Stage and commit
git add app.py
git commit -m "fix: patch panel nesting / filter classes"
```

## Contributing

Fork, branch, edit `app.py`, test via curl or browser. Keep changes minimal and focused on the mock protocol or scandinavian design tokens.

## License

Experimental prototype — no license yet.