# UI change plan

Based on: UI commit `0d3c300` (daily-expense-ui) · wireframe commit: the one recorded in `daily-expense-ui/docs/wireframe-sync.md` (daily-expense-prototype) · 2026-11-07
How to use: implement the items in the suggested order; each is independent unless it names a dependency. When an item is done, tell the user, so the next run of the skill marks it implemented and removes it from the wireframe's planned list.
Sizes: phone frames (`wireframes.html`) are the app scaled by 0.77 (`wireframe px / 0.77`). The desktop page `wireframes-desktop.html` is drawn at the app's real size (1440 × 900), so its CSS values are app px as they are; `wireframes.html` only shows it scaled. Colors, ratios and texts are exact.
Theme tokens: the desktop mockup uses its own variable names; in the app use the theme tokens of `src/styles/tokens.css`: mockup `--acc` → `--t-acc`, `--acc-l` → `--t-acc-l`, the `--g1`/`--g2` gradient → `--t-card`, `--ink` → `--text`, `--mute` → `--muted`, `--line` → `--border`, `--exp` → `--expense`, `--inc` → `--income`. The mockup's six theme swatches are illustrative: use the app's themes (`components/themes.ts`).
Rules behind every desktop item: `docs/screen-registry.md` → "Desktop layout (≥ 1024px, mouse)" (the user's decisions with reasons). Read it with the item.

## Order and dependencies
No open items. P24–P31 are built (see Implemented). The phone layout must not change: every desktop rule lives behind `useLayout() === 'desktop'` (`src/layout/useLayout.ts`) or in `src/styles/desktop.css` under `html.desk`.

## Open for the user
Decisions made while building the desktop layout, to confirm or reverse:
- 4.0 has no "Đóng kỳ" row action (a period is closed only by creating the next one, 4.3).
- On the Thu nhập sheet the Loại of an existing row cannot change; savings rows have no description; "Không nguồn gốc" in a new row clears and greys the description (R3.1); incomes accept a minus sign (D60).
- Thống kê keeps the app's ring with its legend; the frame `#d5-3` still draws bars with %: redraw the frame as the ring.
- 8.0 / 8.1 and the 6.0 jump list were not checked visually against the frames; 7.0 / 6.0 keep the phone's top blocks (the frame's three KPI cards on 7.0 and the hero's mini cards on 8.0 are not built).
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
- P31 desktop parts: 8.0 / 8.1 switch and split screen `6aedd26`; 7.0 transfers table, Số dư ban đầu in place `f8ace8f`; 6.0 jump list, in-place values and Email, theme grid, file drop `7f323ea`; Mục tiêu target in place `6e73639`; Thống kê hover crosshair `4c190c4`; new-account sidebar fix `c80d865`, `0d3c300`
