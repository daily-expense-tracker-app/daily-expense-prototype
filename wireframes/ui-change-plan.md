# UI change plan

Based on: UI commit `bc7ceea` (daily-expense-ui) · wireframe commit `208157a` (daily-expense-prototype, `wireframes/`) · 2026-10-29

How to use: read `wireframes/screens/wireframes.html` (open it through a local server, e.g. `python -m http.server` in
`wireframes/screens`) next to this file; every item names its frame anchors (`#s5-1` …). Implement the items in the order
below. When an item is done, tell the user, so the next run of the `plan-ui-changes` skill marks it implemented and removes
it from the wireframe's planned list. Frame sizes: the wireframe phone is 300px wide, so most sizes are the app's ×0.77
(the tab bar ×0.94); values below are already converted to the app's px unless marked "wireframe px".

Every item also needs, per the UI repo's CLAUDE.md: a line in `CHANGELOG.md` under the newest block, `npx tsc --noEmit`
and `npm test`, `docs/screens.md` rows kept in step (retired numbers stay retired), no explanatory text on screen.

## Order and dependencies
1. **P6** dialog buttons (small, independent).
2. **P2** merge 3.0 into 7.0 (independent).
3. **P1** remove 1.0 / 1.1 (independent; touches e2e helpers every test uses, so do it before writing new e2e).
4. **P3 + P4 together**: the new bottom bar (P3) removes the Thống kê and Tiết kiệm tabs; P4 gives Thống kê and Cài đặt their new entry points. P3 alone would leave Thống kê unreachable.
5. **P5** plain categories (schema v2; independent of the others, do it last because of the migration).
6. **P7** day totals (independent, small; any time).

## P1. Remove 1.0 Welcome and 1.1 Your Name · status: todo
- **Wireframe:** frames `#s8-1`, `#s2-0` (captions); no frames for 1.0 / 1.1 any more. Registry: 1.0 and 1.1 are retired numbers.
- **Behavior:** a new account (8.1 Tạo tài khoản) lands on 2.0 Home. Its name is "Bạn" until the user renames it with the pencil (→ 2.1), and its first period "Tháng <month>" (current month) already exists. Any account that has no data yet gets the same defaults automatically and also lands on 2.0 once (this includes the account that starts over with empty data after a forced password reset, 8.2). After that the app opens on the active period's 5.0 as today. 2.0's ‹ still goes to `/`.
- **Changes:**
  1. `src/domain/types.ts`: add a function that builds the starting data: `emptyData()` plus `userName: 'Bạn'` (text from `t('home:defaultName')`, new key, value `Bạn`) plus the first period via `ensureFirstPeriod(d, t('periods:defaultName', { month }), today)`. Keep `emptyData()` as it is (tests, import and the vault use it).
  2. `src/state/store.ts`: `start` now saves `prev ?? <starting data>` (still `prev ??`, so a 409 re-apply never overwrites data from another device).
  3. `src/App.tsx` `Root`: when there is no data, run `start()` in an effect and then `nav('/menu', { replace: true })`; render nothing meanwhile. Check `state/session.ts` first: this must run only once the vault has been read (auth `signed-in` with data loaded); if `data` can still be `null` while loading, wait for loading to finish so existing data is never replaced. The existing "named account without periods gets its first period" effect stays.
  4. `Guard` in `src/App.tsx`: `ready` is just `data !== null` (no name needed).
  5. Data saved by the old 1.1 flow always has a name, but older or imported data may have `userName: null`: show `d.userName ?? t('home:defaultName')` in the 2.0 greeting and in the 2.1 sheet's initial value. No schema change.
  6. Delete `src/screens/S1_0_Welcome/` (both files), the `welcome` namespace (`src/i18n/locales/vi/welcome.json`, its imports and entries in `src/i18n/index.ts`), the `.welcome-field`/`.welcome-fill`/`.welcome-foot` CSS if nothing else uses them (8.0 and 8.2 still use `.welcome`, `.welcome-top`, `.logo`, `.welcome-title`), and the `S1_*` imports in `App.tsx`.
- **Remove:** `S1_0_Welcome.tsx`, `S1_1_YourName.tsx`, `welcome.json`, the `askName` / `start` / `next` keys, comments that mention 1.0 / 1.1 (`routes.tsx`, `App.tsx`, `types.ts`).
- **Tests and docs:** unit tests: `state.test.ts` (start now creates the first period and a name), `basics.test.ts` (`emptyData()` unchanged), a test for the starting-data function. e2e: `e2e/helpers.ts` `signUp` no longer clicks "Bắt đầu mới" or types a name: after "Tạo tài khoản" it expects the 2.0 greeting `Xin chào, Bạn 👋`; tests that need a name rename via the pencil (2.1) and go back with ‹ to 5.0; `e2e/accounts.spec.ts` line ~154 (start over) now expects 2.0 instead of the "Bắt đầu mới" button. `docs/screens.md`: delete rows 1.0 and 1.1 and add them to the retired numbers sentence; 2.0 "How to open": `#/menu` (5.0 ☰), or right after Tạo tài khoản; 8.0 / 8.1 rows unchanged. `docs/plan-first-page.md` and README "2.0 notes" if they describe 1.0 / 1.1.

## P2. Merge 3.0 Overview into 7.0 Savings · status: todo
- **Wireframe:** frames `#s7-0`, `#s7-0b`, `#s2-0`, `#s2-1`. Registry: 3.0 is retired, 7.0 is the merged page.
- **Behavior:** 7.0 (title "Tiết kiệm", back → where it was opened from, fallback `/menu`) shows, top to bottom:
  1. the violet total card (`.sum grad-violet`): label "Tổng tài sản", the total (`wealth(d).total`, = fund + active period's Số dư), and the two-colour share bar (`wealth(d).shares`, only when both parts are > 0; amber = fund, teal = period, as on 3.0 today);
  2. the section label "Kỳ đang theo dõi" and the active period card (same card as 3.0: `.mcard.edge-teal`, calendar icon, name, dates, "Số dư" + ` · <share>%` when `shares` exists, the balance, ›; tap → `/periods/<id>/log`); hidden when there is no active period;
  3. a row (`.sec-row`) "Tiết kiệm · <fund balance>" on the left and "Gửi +<in> · Rút −<out>" on the right (smaller, same colour). It replaces the amber fund card, so remove `.sumc.grad-amber.amber-shadow` from this page;
  4. the "Số dư ban đầu" button (`.basebtn`) while there is no base, then the transfers newest first (unchanged), then the base card pinned last (unchanged).
  Empty case (no base, no transfers): total = the period's Số dư alone, no bar, the period card shows "Số dư" without a percentage, the row reads "Tiết kiệm · 0" / "Gửi +0 · Rút −0", then the Số dư ban đầu button.
  2.0 Home has two cards only: Ghi chép and Tiết kiệm.
- **Changes:**
  1. `src/screens/S7_0_Savings/S7_0_Savings.tsx`: add the total card, the period card and the row above the transfers using `wealth(d)` (copy the markup from `S3_0_Overview.tsx`, minus the fund card); remove the amber `sumc`.
  2. `src/screens/S2_0_Home/S2_0_Home.tsx`: remove the `/overview` hub (first entry of `HUBS`).
  3. `src/routes.tsx`: remove the `3.0` route and the `S3_0_Overview` import; update the comments that list "3.0" as an opener (`S5_0_PeriodDetail.tsx` comment on `back`, `depthOf`).
  4. i18n: `savings.json` gains `totalAssets` ("Tổng tài sản"), `activePeriod` ("Kỳ đang theo dõi") and `section` ("Tiết kiệm", the row label); `home.json` loses `hub.overview` and the whole `overview` block. The `fund` key in `savings.json` can go if nothing else uses it (check `common:savingsFund`).
  5. CSS: add `.sec-row` (flex, space-between, baseline-aligned; left text in the `.sec-lbl` style, right text a little smaller, weight 600; margin about 10px 2px 6px). Remove `.sumc.amber-shadow` (`components.css` line ~360) if unused afterwards.
- **Remove:** `src/screens/S3_0_Overview.tsx`, route `/overview`, `hub.overview`, `overview.*` keys.
- **Tests and docs:** update tests that reach `/overview` or the Tổng quan hub (`grep -rn "overview\|Tổng quan" src e2e`); a render test for 7.0's total (fund 6.000 + period 10.500 = 16.500, bar 36% / 64%). `docs/screens.md`: delete row 3.0 (retired), 7.0 name stays "Savings", "How to open": `2.0 → Tiết kiệm`; 2.0 row unchanged.

## P3. Bottom bar: Ghi chép · ＋ · Mục tiêu with a curved notch · status: todo
- **Wireframe:** frames `#s5-1`, `#s5-1b`, `#s5-2`, `#s5-0m`, `#s5-0p`, `#toast`.
- **Behavior:** the 5.0 bar has two tabs, Ghi chép (5.1) and Mục tiêu (5.2), with the raised ＋ in the middle. The white bar rises in a smooth round dome around the ＋ (a notch drawn as part of the bar, its edge line follows the curve). Tabs are pills: icon and label side by side, the selected tab has a teal-tinted pill. The Thống kê and Tiết kiệm tabs are gone (see P4 for Thống kê; 7.0 is reached from the 2.0 menu only). On a read-only (past) period: the two tabs share the whole bar evenly, with no ＋ and no notch (this is `slot={!readOnly}` from commit `f21b818`, which stays).
- **Changes:**
  1. `src/routes.tsx`: `PERIOD_TABS = ['log', 'goals']`; `S5_0_PeriodDetail.tsx` `TABS` keeps only `log` and `goals` (remove the `stats` and `savings` entries and the `onSelect` `savings` branch); the "none on Thống kê" part of `plus` goes away (＋ is `null` only for read-only periods).
  2. `src/components/BottomBar.tsx`: markup unchanged (`Raise` + `nav.tabbar`), but tab buttons now sit beside the slot. With two tabs `half` = 1, so one tab each side of `.fab-slot`.
  3. `src/styles/components.css`, bar styles (app px):
     - `.tabbar`: keep height 64px, white background, top border; add `overflow: visible`.
     - `.tabbar .fab-slot`: `flex: none; width: 90px` (was `flex: 1`); on a read-only period there is no slot, tabs `flex: 1`.
     - `.tabbar button`: `flex-direction: row; justify-content: center; gap: 5px; font-size: 12px; margin: 0 8px; padding: 10px 0; border-radius: 999px`; its `i` (icon): `font-size: 16px; padding: 0; background: none; filter` as today (grayscale, 60% opacity when not selected).
     - `.tabbar button.on`: `background: #ccfbf1`; text colour `--teal-d`; the icon loses its own pill background (`.tabbar button.on i { background: none }`).
     - Notch: `.tabbar::before` (not on the read-only bar) centred, `width: 150px; height: 47px; top: -46px; margin-left: -75px;` background an SVG with `viewBox="0 0 140 44"` and `preserveAspectRatio` default: path `M0,42 L8,42 C24,42 33,23 38.9,16.9 A44,44 0 0 1 101.1,16.9 C107,23 116,42 132,42 L140,42` closed with `L140,44 L0,44 Z` filled `#fff`, plus the same path (not closed) stroked `#e2e8f0`, width 1, no fill. The 1px bar border-top is covered under the dome by the SVG's fill. (The wireframe class is `.tabbar.two::before`; copy the data-URI from `wireframes/screens/wireframes.html`.)
     - `.fab-wrap`: `bottom: 25px` (was 30px), so the ＋ sinks about 5px into the dome and a white rim of about 9px shows between it and the curve. The ＋ stays 66px with its 4px white ring.
- **Remove:** `tab.stats`, `tab.savings` keys from `detail.json` only after P4 uses its own key for the title (see P4); the `savings` entry in `TABS`.
- **Tests and docs:** e2e that clicks the Thống kê or Tiết kiệm tab (`grep -rn "Thống kê\|Tiết kiệm" e2e`); a unit/render test that the bar has two tabs and the read-only bar has no slot. `docs/screens.md`: 5.0 "Type": `Page, bottom bar (Ghi chép · ＋ · Mục tiêu)`; the 7.0 "How to open" no longer mentions the bottom bar; "Shared parts → bottom bar (5.0)" unchanged.

## P4. Thống kê as its own page, opened from the summary card; Cài đặt in the ⋯ menu · status: todo
- **Wireframe:** frames `#s5-3`, `#s5-3b`, `#s5-0m`, and the pill on `#s5-1`, `#s5-1b`, `#s5-2`, `#s5-0p`, `#toast`. Registry: 5.3 is now a "Page (opened from the 5.0 summary card)".
- **Behavior:**
  - The 5.0 summary card (`.sumc.grad-teal`) gets a small pill "📊 Thống kê ›" under the Thu / Chi lines, right-aligned. Tapping the pill opens 5.3; it is shown on active and past periods alike.
  - 5.3 is a page of its own (route `/periods/:id/stats`): header with ‹ (back to where it was opened from, fallback `/periods/<id>/log`), title "Thống kê" and a sub line with the period name. No summary card, no bottom bar, no ＋. The body is the existing carousel (chart 1 Sinh hoạt ring, chart 2 category ring) unchanged.
  - The ⋯ menu of 5.0 lists "Cài đặt" first (→ `/settings`, also on past periods), then "Sửa kỳ" (active period only), then "Xóa kỳ" (red). 6.0's ‹ returns to 5.0 (`useBack('/menu')` already goes back through history).
- **Changes:**
  1. `src/routes.tsx`: add a route `{ num: '5.3', path: '/periods/:id/stats', depth: 3, element: <S5_3_StatisticsPage /> }` listed before `/periods/:id/:tab`; make `pageKey` keep `/periods/:id/stats` distinct from the 5.0 page key (its current regex collapses every `/periods/:id/<x>`), and `depthOf` return the route's depth for it. 5.0's unknown-tab redirect (`PERIOD_TABS`) then no longer sees `stats`.
  2. New `src/screens/S5_0_PeriodDetail/S5_3_StatisticsPage.tsx` (or make `S5_3_Statistics` the page): `Header` with `onBack`, title from `detail:stats.title` ("Thống kê") and the period name in the `hd-sub` line; `<div className="page">` containing the existing `S5_3_Statistics` carousel (no `with-bar`). Look the period up with `findPeriod`; missing → `Navigate to="/"`.
  3. `S5_0_PeriodDetail.tsx` `SummaryCard`: add `<button className="chip-st" onClick={...}>📊 {t('card.stats')} ›</button>` inside `.right`, after the Chi line; it navigates to `/periods/${p.id}/stats`. Remove `{tab === 'stats' && …}`.
  4. Same file, ⋯ menu: add `<button onClick={() => { setMenu(false); nav('/settings'); }}>{t('common:settings')}</button>` before the "Sửa kỳ" button.
  5. CSS `.chip-st` (app px; wireframe: 10px font, 2px 8px padding): `display: inline-block; margin-top: 4px; padding: 3px 9px; border-radius: 999px; background: #ffffff33; color: #fff; font-size: 11px; font-weight: 700; line-height: 1.5;` (a `button` reset: no border).
  6. i18n (`detail.json`): add `card.stats` ("Thống kê") and `stats.title` ("Thống kê"); remove `tab.stats` and `tab.savings`.
- **Remove:** the `stats` tab in `PERIOD_TABS` / `TABS`, the `tab.stats` and `tab.savings` keys.
- **Tests and docs:** e2e/unit tests that open 5.3 via the tab; add one that taps the pill, sees the charts, goes back. `docs/screens.md`: row 5.3 "Type" `Page`, "How to open" `5.0 summary card → Thống kê ›`, file `S5_0_PeriodDetail/S5_3_Statistics.tsx` (plus the page file if split); 5.0 row "How to open" unchanged; 6.0 row: `2.0 → ⚙, or 5.0 ⋯ → Cài đặt`.

## P5. Plain categories and the "Đặt làm mục tiêu" switch · status: todo
- **Wireframe:** frames `#s5-6` (edit a goal, switch on), `#s5-6b` (Sinh hoạt), `#s5-6c` (add, plain), `#s5-6d` (add, goal), `#s5-4`, `#s5-5`, `#s5-7`, `#s5-2`, `#s5-3b`. Registry: 5.6 is "Add / Edit Category", 5.7 "Delete Category".
- **Behavior:** a category is a goal only when its switch "Đặt làm mục tiêu" is on. A new category starts with the switch **off** (everywhere, including ＋ on 5.2). A plain category has name, icon, colour only: no planned amount, no done state. It is selectable on 5.4 / 5.5, counts in the 5.3 chart-2 ring and legend (chart name stays "Mục tiêu"), and in Chi, but has no card on 5.2, is not in 5.2's "Đã chi … / mục tiêu …" totals, and adds nothing to the reserve (so Còn lại is unaffected). Switching an existing goal off keeps its entries and hides it from 5.2; switching a plain category on shows the amount field ("Mục tiêu kỳ này") and adds its card to 5.2. Sinh hoạt has no switch (always a goal; name locked).
- **The 5.6 sheet** (title "Thêm danh mục" when creating, "Sửa danh mục" when editing): name field with icon, "Biểu tượng & màu:" swatches, icon grid, then the switch row (label "Đặt làm mục tiêu" on the left, switch on the right), then (switch on only) the amount box ("Mục tiêu kỳ này"), then on edit the "Đã chi trong kỳ" card (the progress bar only when the switch is on), "Lưu", then on edit and switch on "✓ Hoàn thành mục tiêu" / "↺ Mở lại mục tiêu", and on edit "🗑 Xóa danh mục này" (→ 5.7, title "Xóa danh mục “…”?", entries still move to Sinh hoạt). Create mode shows only "Lưu". "Lưu" is enabled when the name is not empty and, with the switch on, the amount is set (≥ 0).
- **Changes:**
  1. **Schema v2** (stored data changes: follow plan-1.0 §3–5, the data format is precious). `src/data/schema/v2.ts`: copy of `v1.ts` with `Goal.isGoal: boolean` added (v1.ts stays frozen); `schema/current.ts` re-exports v2 and `CURRENT_VERSION = 2`; `schema/zod.ts` goal gets `isGoal: z.boolean()`; `src/data/migrations/v1_to_v2.ts`: for every period, every goal gets `isGoal: true`, `schemaVersion: 2` (typed against v1 and v2), registered in `STEPS` as `{ from: 1, run: v1ToV2 }`. Fixture `src/data/__fixtures__/v2-sample.json` (keep `v1-sample.json` as the migration input); tests: v1 fixture → v2 equals the v2 fixture, v1 export files still import, v2 round-trips, tests that hard-code the version change: `data.test.ts` line ~76 (`from: 1` → `from: 2` for current data) and ~79 (the "newer" example `schemaVersion: 2` → 3); its step tests use a simulated "v2" options object (`{ ...v2, steps: [toV2] }`), which should be renamed to v3 so it does not clash with the real v2; `basics.test.ts` line ~75 expects `schemaVersion: 1` (→ 2); `vault.test.ts` uses 99, fine. `domain/__fixtures__/sample.ts` goals get `isGoal: true`. The export envelope (`so-chi-tieu`) does not change.
  2. `src/domain/goals.ts`: `GoalInput` gets `isGoal`; `saveGoal` stores `isGoal`, stores `target` as given when `isGoal` (else keeps the previous target or 0) and sets `done: false` when `isGoal` is false; new goals are `isGoal` per the input and not done.
  3. `src/domain/calc.ts`: `reserve` and `goalTotals` only count goals with `isGoal`; `goalSegments` (chart 2) keeps all categories; `categoryOf` unchanged. Add a helper (e.g. `goalsOf(p) = p.goals.filter(g => g.isGoal)`) used by 5.2.
  4. `src/screens/S5_0_PeriodDetail/S5_2_Goals.tsx`: map `goalsOf(p)` instead of `p.goals`.
  5. `S5_6_GoalSheet.tsx`: state `isGoal` (initial: the goal's value; `false` when creating; Sinh hoạt mode has no switch row); render the switch row after the icon grid; the `AmountBox` only when `isLiving || isGoal`; `valid` as above; the info-card bar and the Hoàn thành button only when `isGoal`; titles and delete text from the new keys.
  6. `S5_4_ExpenseSheet.tsx`: unchanged logic (tiles are all `p.goals`); the last tile text key `expense.newGoal` → "Danh mục mới"; `onCreated` still selects the new category.
  7. `S5_7_DeleteGoal.tsx`: unchanged logic; texts from new keys.
  8. Switch styling (app px; wireframe `.tgl-row` / `.switch`): row `display: flex; align-items: center; justify-content: space-between; padding: 10px 14px; margin: 10px 0; border-radius: 14px; background: #f8fafc; border: 1px solid var(--border); font-weight: 700`; switch 48×28, track `#cbd5e1`, knob 24px white with a soft shadow, 2px inset; on: track `var(--teal)` and the knob moved right by 20px. It is a real `role="switch"` button with `aria-checked`.
  9. i18n (`detail.json`): `goalSheet.add` "Thêm danh mục", `goalSheet.edit` "Sửa danh mục", `goalSheet.asGoal` "Đặt làm mục tiêu", `goalSheet.delete` "🗑 Xóa danh mục này", `deleteGoal.title` "Xóa danh mục “{{name}}”?", `deleteGoal.done` "Đã xóa danh mục", `expense.newGoal` "Danh mục mới". (`goalSheet.target`, `livingMax`, `complete`, `reopen`, `spentInPeriod`, `name`, `iconColor` unchanged.)
- **Remove:** nothing is deleted; the old texts above are replaced.
- **Tests and docs:** `calc` tests: reserve / totals ignore plain categories, chart-2 segments include them; `goals` tests: save with the switch off and on, toggling off clears `done`; component test for the sheet (switch hides the amount, default off on create); e2e: create a plain category from 5.4 and use it, it is absent from 5.2, present in 5.3; `docs/plan-1.0.md` §3 (data) and R2 (goals): note `isGoal`; `docs/screens.md`: 5.6 "Add / Edit Category · Thêm / Sửa danh mục", 5.7 "Delete Category · Xóa danh mục “…”?", 5.4 "＋ Danh mục mới" text if mentioned.

## P6. Two-button dialogs: Hủy narrow, labels on one line · status: todo
- **Wireframe:** frames `#s4-2`, `#s4-3`, `#s5-7`, `#s6-2`, `#s6-3`.
- **Behavior:** in every dialog with two buttons (`.dialog .btn-row`): the cancel button (first) takes about a third of the row, the action button the rest; labels are centred, never wrap ("Thay thế dữ liệu" must stay on one line at a 360px-wide screen).
- **Changes:** `src/styles/components.css`: `.dialog .btn-row .btn { display: flex; align-items: center; justify-content: center; white-space: nowrap; padding-left: 10px; padding-right: 10px; }` and `.dialog .btn-row .btn:first-child { flex: 0 0 34%; }` (keeps `.btn-row`'s `gap: 8px`; sheets' `.btn-row` rows such as 5.4's "Lưu & thêm tiếp" / "Lưu" are not inside a `.dialog` and stay as they are).
- **Remove:** nothing.
- **Tests and docs:** visual check of 4.2, 4.3, 5.7, 6.2 and the sign-out dialog at 360px; no doc rows change.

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
(none yet)
