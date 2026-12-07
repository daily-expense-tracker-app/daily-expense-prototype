# UI change plan (archive)

**Closed 2026-12-08.** No new items: the skills that wrote and built this plan were retired. New work is planned per Trello ticket in `daily-expense-wiki/plans/` (skill `plan-tickets`) and built by the `implement` skill, which draws the wireframe first. This file stays as the record of P1–P50, which registry entries link to.

Based on: UI commit `7e25204` (daily-expense-ui) · 2026-11-29
How to use: implement the items in the suggested order; each is independent unless it names a dependency. When an item is done, tell the user, so the next run of the skill marks it implemented and removes it from the wireframe's planned list.
**Wireframe structure (changed 12/11/2026):** the wireframe is no longer one page. `wireframes.html` is an entry page with a menu; the frames are in `wireframes/<page>.html` (start, period, goals, stats, savings, periods, settings, system), each page with its phone frames first and its desktop frames after. Frame anchors are unchanged; refer to a frame as `wireframes/<page>.html#<anchor>` (e.g. `wireframes/savings.html#s7-4`). Old links `wireframes.html#<anchor>` still forward to the right page. References already in the UI repo stay as they are.
Sizes: phone frames are the app scaled by 0.77 (`wireframe px / 0.77`); the values below are already app px. The desktop page `wireframes-desktop.html` is drawn at the app's real size (1440 × 900), so its CSS values are app px as they are.
Theme tokens: the desktop mockup uses its own variable names; in the app use the theme tokens of `src/styles/tokens.css`: mockup `--acc` → `--t-acc`, `--acc-l` → `--t-acc-l`, `--acc-d` → `--t-acc`, `--ink` → `--text`, `--mute` → `--muted`, `--line` → `--border`, `--exp` → `--expense`, `--inc` → `--income`, `--amber` → `#EAB308` / the app's amber.
Rules behind every item: `docs/screen-registry.md` → "Baseline and planned changes" (the user's decisions with reasons). Read the entry an item names.

## Order and dependencies
No open item: P43–P50 were built in the UI (see Implemented). The admin page 9.x was built in the UI by `0d1396c` (ticket #12). The next items come from new wireframe changes.

## Open for the user
Decisions made while building the desktop layout, to confirm or reverse:
- 4.0 has no "Đóng kỳ" row action (a period is closed only by creating the next one, 4.3).
- On the Thu nhập sheet the Loại of an existing row cannot change; savings rows have no description; "Không nguồn gốc" in a new row clears and greys the description (R3.1); incomes accept a minus sign (D60).
- Thống kê keeps the app's ring with its legend; the frame `#d5-3` still draws bars with %: redraw the frame as the ring.
- The 6.0 jump list was not checked visually against the frame; 6.0 keeps the phone's top blocks.
- `e2e/desktop.spec.ts` passes against the dev server (`E2E_BASE_URL=http://localhost:5174/`); the default port 4174 needs `APP_ORIGIN` of the service to list it.

## Implemented
Built in the UI, details dropped from this plan (see `daily-expense-ui` git history):
- P1 remove 1.0 / 1.1: `45436cd`
- P2 merge 3.0 into 7.0: `2c29674`
- P3 + P4 two-tab bottom bar, Thống kê page, Cài đặt in ⋯: `e448cdc`
- P5 plain categories, schema v2: `ce131e4`
- P6 two-button dialogs: `32ba32f`
- P7 day total pill: `5fb9ca7`
- P8 Material icons: `85217d7`
- P9 theme tokens: `c2c9993`
- P10 summary card layout: `1256b14`
- P11 pill-track slider: `eb60398`
- P12 floating bottom bar: `9e2b8e0`
- P13 goals blocks / list: `905f4bb`
- P14 theme picker 6.4, schema v3: `7b71f31`
- P15 update notice: `4f055b3`
- P16 5.1 rows and day boxes: `70f3ef5`
- P17 no untracked tile, none selected by default, label "Không nguồn gốc": `5699902`
- P18 5.2 untracked category, two-tone Sinh hoạt bar: `80e0704`
- P19 5.3 Mục tiêu chart counts untracked: `3037009`
- P20 5.3 calendar, line graph, Chỉ tính sinh hoạt: `f6b7999`
- P21 5.3 several months, vertical month paging: `c58dc41` (month pager keeps the tallest month's height and clips to one month: `032ad3c`)
- P22 sticky swipe between 5.0 tabs and 5.3 charts: `4ed9023`, `3fa6f8d`
- P23 6.0 settings in two groups; living max and highlight amount per period, schema v4: `032ad3c`
- P24 themed date picker, phone sheet and desktop popover: `1405496`
- P25 desktop shell, sidebar with period timeline, Thu gọn: `8577be1`
- P26 desktop dialogs and popovers, list picker: `8622e8e`
- P27 desktop period page, Thống kê as a tab, goals panel: `6429c1b`
- P28 desktop sheet (inline add / edit, insert line, keys, row menu): `4488eeb`
- P29 desktop Mục tiêu grid and Thống kê side by side: `a6c91b0` (gaps in P31)
- P30 desktop 4.0 + 2.0 table, 7.0, 6.0, 8.0: `8fbec86` (gaps in P31); desktop e2e spec `db3f588`; theme switch keeps the desktop layout: `52982c7`
- P32 sign-in screens always orange: `3b542bd`
- P33 desktop sign-in landing page with a floating card: `fa74c4b` (card brand row, no password hint, invite code: `96d6cfa`, `6262962`)
- P34 live previews (preview mode, looping demo, silver devices): `5a32c99`
- P35 user comments from `docs/user-comments/`: `8289e36`
- P31 desktop parts: 8.0 / 8.1 switch and split screen `6aedd26`; 7.0 transfers table, Số dư ban đầu in place `f8ace8f`; 6.0 jump list, in-place values and Email, theme grid, file drop `7f323ea`; Mục tiêu target in place `6e73639`; Thống kê hover crosshair `4c190c4`; new-account sidebar fix `c80d865`, `0d3c300`
- P42 clean URLs, BrowserRouter: `d7cee0a`
- P38 sign-up blank start, tappable Mã mời tip: `12b3481`
- P39 more space between label and input in the auth forms: `0b93c3f`
- P40 round split theme swatches on the landing page: `9c71948`
- P41 landing page keeps its reading position on reload: `2e7f14f`
- P36 welcome page `/welcome`: `0dabf5b`
- P37 sign-in / sign-up popup on `/welcome`: `dbaa561`
- 5.6 Add / Edit Category redesign (built without a plan item): `03bc22b`
- Desktop fixes built without a plan item: page background fills the window, 5.0 sheet without the inner rounded box or scrollbar gutter, sheet and panel as tall as their content, 40px "＋ Danh mục", Tổng row highlighted, clearer card edges: `97d1f73`
- P43 savings wallets, stored data v6 and domain: `521b10e`
- P44 7.0 wallet list, 7.4 wallet page, 7.1 / 7.2 / 7.3: `281d4cc`
- P45 desktop 7.0 total card and wallet table: `bb691d1`
- P46 5.10 wallet field and Chọn ví list, per-wallet limit, Thu nhập rows: `4dbe05a`
- P47 savings goal per wallet: `d3c0e8c`
- P48 deposit cannot exceed the period's Số dư: `44f282c`
- P49 desktop 5.1 category filter as a dropdown: `cab9538`
- P50 desktop 5.0 totals row aligned with the sheet and the panel: `5c92aeb`
