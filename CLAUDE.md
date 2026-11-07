# Sổ chi tiêu: wireframes

Wireframe-only repo for the expense tracker. The app is in `daily-expense-ui` and `daily-expense-service` (separate repos). See `README.md` for the file map.

- `wireframes.html` (repo root) is the design. The UI at the baseline commit named in its header is the truth for existing screens; planned changes listed in `docs/screen-registry.md` are deliberately ahead of the UI and must not be reverted.
- `docs/ui-change-plan.md` holds only open items; built items collapse to one line under "Implemented".
- Skills: `daily-expense:sync-wireframe` (UI to wireframe), `daily-expense:plan-ui-changes` (wireframe to plan).
- Vietnamese UI texts, 300px phone frames (about 0.77 of the app's px). No explanatory text on screen. Never add names or figures from anyone's personal data.
- On Windows, run Python with `-X utf8` when it prints Vietnamese.
- Design experiments ("let's try X"): edit `wireframes.html` directly, since git can revert it. Make a separate temp page in `temp/` only when the user asks for one.
- `temp/` (repo root) is where every temp file made during work goes: comparison pages, redesign tries, exports, backups, drafts for the user to review, judge or keep a copy of. It is ignored by git and may be outdated: never treat it as the design or a source of truth, and never commit it. Delete a temp file once its work is done and it is no longer needed (check first that it is not the only copy of something the user still wants). If a file is useful as a reference (logic, sample data, a seed), adapt it into `docs/` instead of leaving it in `temp/`.
- Layout: `wireframes.html` (the design; its "Desktop" section embeds `wireframes-desktop.html`, the desktop layout as a live page, edited like the frames), `docs/` (screen registry, sample data and seed, logic rules, decisions, UI change plan), `temp/` (scratch, ignored).
- Write down every change made in a session, in the same turn, in the "Baseline and planned changes" list of `docs/screen-registry.md` (wireframe-only bug fixes go in its corrections note). `daily-expense:plan-ui-changes` reads that list plus the commits since the last sync to find what the UI must build, so a change that is not written down is lost.
  - Record what the frames cannot show: decision rules and mechanics (thresholds, defaults, what is counted or hidden, swipe and scroll behavior, when something opens or settles, edge cases), with the rule's exact wording and the numbers, and the frame anchors it belongs to. A picture alone is not enough.
  - Record the user's decisions and their reasons when they chose between options; if an answer was an assumption of yours, mark it as one.
  - Commit messages name the changed screens and rules in a line or two, so the commit range alone tells the planner what moved.
- When asking the user a question or listing open points (in the final summary or in a dialog), make each one stand alone: say which screen and control it is about, describe the situation with a concrete example from the sample data, give the options with what the user would see under each, and end with a recommendation. No shorthand such as "the switch" or "assumption: months up to the current" without that context; the user may read only the question.
