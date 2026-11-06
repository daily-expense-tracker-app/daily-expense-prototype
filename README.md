# Sổ chi tiêu: wireframes

The design source for the Sổ chi tiêu expense tracker (Vietnamese UI, mobile-first PWA). The app itself lives in `daily-expense-ui` (web) and `daily-expense-service` (backend); this repo holds only the wireframe.

| Path | Content |
|---|---|
| `screens/wireframes.html` | **The wireframes**: one frame per screen of the app, plus design changes that are not in the app yet |
| `screens/screen-registry.md` | Index of all screens, the UI baseline commit and the planned changes |
| `screens/sample-data.md` | Fictional sample data behind the frames |
| `ui-change-plan.md` | The open work for the UI repo: what the wireframe changes that the app does not have yet |
| `logic/logic-rules.md` | Hidden behavior rules (periods, goals, entries, calculations, ＋ button, savings) |
| `decisions.md` | Decision log D1… (newest wins) |

**Preview:** from `screens/`, run `python -m http.server 8765 --bind 127.0.0.1`, then open `http://127.0.0.1:8765/wireframes.html#s5-1` (also configured in `.claude/launch.json`).

**Workflow:** design on the wireframe first, run the `plan-ui-changes` skill to write `ui-change-plan.md`, build it in the UI repo, then `sync-wireframe` records the new UI baseline. No explanatory text inside a frame: only labels, values and actions; explanations go in the captions.
