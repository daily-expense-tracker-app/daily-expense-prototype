# Sổ chi tiêu: wireframes

The design source for the Sổ chi tiêu expense tracker (Vietnamese UI, mobile-first PWA). The app itself lives in `daily-expense-ui` (web) and `daily-expense-service` (backend); this repo holds only the wireframe.

| Path | Content |
|---|---|
| `wireframes.html` | **Entry page**: UI baseline, main flow, and a menu of the wireframe pages |
| `wireframes/*.html` | **The wireframes**, one page per part of the app (start, period, goals, stats, savings, periods, settings, system): one frame per screen, phone frames first, then the desktop frames, plus design changes that are not in the app yet |
| `wireframes/wireframe.css`, `icons.js`, `nav.js` | Shared styles, icon sprite and the menu bar of every page; `nav.js` also forwards old links (`wireframes.html#s5-6`) to the right page |
| `wireframes-desktop.html` | The desktop layout (≥ 1024px) as a live page; the pages embed it as frames in their "Desktop" part |
| `docs/screen-registry.md` | Index of all screens, the UI baseline commit and the planned changes |
| `docs/sample-data.md` | Fictional sample data behind the frames |
| `docs/seed-data.json` | The same kind of fictional data as an importable app file (schema 3; the app migrates it on import) |
| `docs/ui-change-plan.md` | Closed archive of the UI change items P1–P50 (built before 2026-12-08); new work is planned per ticket in `daily-expense-wiki/plans/` |
| `docs/logic-rules.md` | Hidden behavior rules (periods, goals, entries, calculations, ＋ button, savings) |
| `docs/decisions.md` | Decision log D1… (newest wins) |
| `temp/` | Scratch files made while working; **ignored by git, may be outdated** |

**Preview:** from the repo root, run `python -m http.server 8765 --bind 127.0.0.1`, then open `http://127.0.0.1:8765/wireframes.html` (or `wireframes.html#s5-1`, which forwards to the page with that frame) (also configured in `.claude/launch.json`).

**Workflow:** a Trello ticket is planned by `plan-tickets` (a plan in `daily-expense-wiki/plans/` that says whether it needs a wireframe step); `implement` draws that step here first, iterates until the user approves, records it in `docs/screen-registry.md` and commits, then builds the ticket; `sync-wireframe` records the new UI baseline when the app changed without the wireframe. No explanatory text inside a frame: only labels, values and actions; explanations go in the captions.
