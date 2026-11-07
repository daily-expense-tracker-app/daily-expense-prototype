# Sổ chi tiêu: wireframes

The design source for the Sổ chi tiêu expense tracker (Vietnamese UI, mobile-first PWA). The app itself lives in `daily-expense-ui` (web) and `daily-expense-service` (backend); this repo holds only the wireframe.

| Path | Content |
|---|---|
| `wireframes.html` | **The wireframes**: one frame per screen of the app, plus design changes that are not in the app yet |
| `wireframes-desktop.html` | The desktop layout (≥ 1024px) as a live page; `wireframes.html` embeds it as frames in its "Desktop" section |
| `docs/screen-registry.md` | Index of all screens, the UI baseline commit and the planned changes |
| `docs/sample-data.md` | Fictional sample data behind the frames |
| `docs/seed-data.json` | The same kind of fictional data as an importable app file (schema 3; the app migrates it on import) |
| `docs/ui-change-plan.md` | The open work for the UI repo: what the wireframe changes that the app does not have yet |
| `docs/logic-rules.md` | Hidden behavior rules (periods, goals, entries, calculations, ＋ button, savings) |
| `docs/decisions.md` | Decision log D1… (newest wins) |
| `temp/` | Scratch files made while working; **ignored by git, may be outdated** |

**Preview:** from the repo root, run `python -m http.server 8765 --bind 127.0.0.1`, then open `http://127.0.0.1:8765/wireframes.html#s5-1` (also configured in `.claude/launch.json`).

**Workflow:** design on the wireframe first, run the `plan-ui-changes` skill to write `docs/ui-change-plan.md`, build it in the UI repo, then `sync-wireframe` records the new UI baseline. No explanatory text inside a frame: only labels, values and actions; explanations go in the captions.
