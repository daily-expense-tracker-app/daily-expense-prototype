# UI change plan

Based on: UI commit `1449882` (daily-expense-ui) · wireframe commit `498aff2` (daily-expense-prototype, `wireframes/`) · 2026-11-06

How to use: read `wireframes/screens/wireframes.html` (open it through a local server, e.g. `python -m http.server` in
`wireframes/screens`) next to this file; every item names its frame anchors (`#s5-1` …). Implement the items in the order
below. When an item is done, tell the user, so the next run of the `plan-ui-changes` skill marks it implemented and removes
it from the wireframe's planned list. Frame sizes: the wireframe phone is 300px wide, so most sizes are the app's ×0.77
(the tab bar ×0.94); values below are already converted to the app's px unless marked "wireframe px".

Every item also needs, per the UI repo's CLAUDE.md: a line in `CHANGELOG.md` under the newest block, `npx tsc --noEmit`
and `npm test`, `docs/screens.md` rows kept in step (retired numbers stay retired), no explanatory text on screen.

## Order and dependencies
P7 only (independent, small).

## P7. Day total badge in each day header · status: todo
- **Wireframe:** frames `#s5-1`, `#s5-1b`, `#s5-0p`, `#toast` (the `.dsum` pill in every day box). Spec: `screens/specs/5.1-logging.md` item 7.
- **Behavior:** every day box on 5.1 (both toggles, active and past periods) shows, right-aligned in its header, the signed sum of that day's rows as a teal pill (`#0F766E`, white text, fully rounded). Chi tiêu: the sum of the day's expenses, shown with the same sign as the rows (e.g. −162). Thu nhập: incomes and savings rows together, each with the sign its row shows (income +, deposit −, withdrawal +), so a mixed day can be positive (+18.750). The pill never turns red (the large-amount threshold applies to rows only).
- **Changes:**
  1. `src/components/EntryRow.tsx` `DayBox`: add a `total: number` prop and render `<div className="day">{dayLabel(date)}<span className="dsum">{signed(total)}</span></div>` (`signed` from `domain/money`; for expenses pass the negated sum, since `minus()` is what the rows use).
  2. `src/screens/S5_0_PeriodDetail/S5_1_Logging.tsx`: both `DayBox` calls pass `total`: expenses `-sum(g.items.map(e => e.amount))`; the income toggle sums each item with its row sign (transfer: deposit negative, withdrawal positive; income: positive; reuse whatever `TransferRow` uses to pick the sign).
  3. `src/styles/components.css`: `.daybox .day { display: flex; justify-content: space-between; align-items: center; padding-bottom: 4px; }` and `.daybox .dsum { background: #0F766E; color: #fff; border-radius: 999px; padding: 2px 10px; font-size: 12px; }` (wireframe px: 1px 8px, 11px).
- **Remove:** nothing.
- **Tests and docs:** a unit test for the sum helper (expense day −162; income day with a 3.000 deposit and a 21.750 income = +18.750); a render test that `DayBox` shows the badge; `docs/screens.md` row 5.1 mentions the day total; `CHANGELOG.md` line.

## Implemented
Built in the UI, details dropped from this plan (see `daily-expense-ui` git history):
- P1 remove 1.0 / 1.1: `45436cd`
- P2 merge 3.0 into 7.0: `2c29674`
- P3 + P4 two-tab bottom bar, Thống kê page, Cài đặt in ⋯: `e448cdc`
- P5 plain categories, schema v2: `ce131e4`
- P6 two-button dialogs: `32ba32f`
