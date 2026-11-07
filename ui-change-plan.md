# UI change plan

Based on: UI commit `73e285c` plus the uncommitted `src/screens/S6_0_Settings/S6_1_SettingSheet.tsx` (daily-expense-ui) · wireframe commit: the one recorded in `daily-expense-ui/docs/wireframe-sync.md` (daily-expense-prototype) · 2026-11-07
How to use: implement the items in the suggested order; each is independent unless it names a dependency. When an item is done, tell the user, so the next run of the skill marks it implemented and removes it from the wireframe's planned list.
Sizes: the wireframe frames are the app scaled by 0.77, so a wireframe px value is about ×1.3 in the app (`wireframe px / 0.77`). Colors, ratios and texts are exact. CSS class names below are the wireframe's (`screens/wireframes.html`); the UI repo already has most of the same names in `src/styles/components.css`.

## Order and dependencies
1. P16 (5.1 rows and day boxes) and P17 (untracked spending has no tile) are independent; do P17 before P18, P19, P20 (they use the label and the grey badge it introduces).
2. P18 (5.2 untracked category, two-tone Sinh hoạt bar) after P17.
3. P19 (5.3 category chart) after P17.
4. P20 (5.3 calendar, graph, switch) after P17.
5. P22 (sticky swipe pager) before P21; P22 also covers 5.0 and the 5.3 chart pair, so P19 and P20 should be in place for the 5.3 part.
6. P21 (several months) last: needs P20 and the vertical pager of P22.

## P16. 5.1 rows and day boxes · status: todo
- **Wireframe:** `#s5-1`, `#s5-1b`, `#s6-4`, `#s6-4b` (the 6.4 preview shows the same rows); registry line "5.1 rows and day boxes".
- **Behavior:** an expense row no longer takes the goal's color as its background. It is a faint tone of the theme, with a small rounded badge in the goal's color and icon before the description. The goal-name chip on the right is removed. Untracked rows get a grey "?" badge and the same row look. The day box becomes a white card with a theme-colored border and a soft shadow (it was a barely visible grey) so the number of items of a day is easy to see. Thu nhập rows keep their current colors; only the day box changes for them.
- **Changes:**
  1. `src/components/EntryRow.tsx` `ExpenseRow`: render `<button class="it rowx">`, then `<i class="ico bd" style="background: PALETTE[color].bg"><CatIcon color/></i>` (untracked: `<i class="ico bd none"><Icon name="q"/></i>`), then `<span class="d">`, then the amount. Drop the inline `background`, the `.tag` span and the `.it.none` branch.
  2. `src/styles/components.css`: `.it.rowx { background: color-mix(in srgb, var(--t-acc-l) 45%, transparent); border: 0; }` (wireframe `.it.exp1`); `.it .ico.bd { width: 27px; height: 27px; border-radius: 9px; }` (wireframe 21px / 7px radius / icon 12px, app icon ≈ 16px); remove `.it.none`, `.it.none .d` and the now unused `.it .tag`.
  3. `.daybox` becomes `background: #fff; border: 1.5px solid color-mix(in srgb, var(--t-acc) 28%, transparent); box-shadow: 0 3px 8px -4px color-mix(in srgb, var(--t-acc) 45%, transparent); border-radius: 14px; padding: 6px 8px 8px; margin-bottom: 12px;` (wireframe padding 5/6/6, margin-bottom 9).
  4. The 6.4 preview (`S6_4_ThemePage.tsx`) uses `DayBox`/`ExpenseRow`, so it follows.
- **Remove:** `.tag` use in expense rows, `.it.none` styles.
- **Tests and docs:** update any test that looks for the goal-name chip or `.it.none`; `docs/screens.md` row 5.1 note; `CHANGELOG.md` (Changed).

## P17. Untracked spending has no tile; default is none; label and badge · status: todo
- **Wireframe:** `#s5-4`, `#s5-5`, plus the rows/legend in `#s5-1`, `#s5-2`, `#s5-3b`; registry lines "5.4 / 5.5 no untracked tile" and "Untracked spending label".
- **Behavior:**
  - The "Không DM" tile is removed from the category picker of 5.4. The sheet opens with **no category selected** (before: Sinh hoạt preselected). Saving without choosing one records the expense as untracked (`category: null`), which still counts toward Sinh hoạt (D47: no change in the calculations).
  - Tapping a tile selects it; tapping the selected tile again clears it (back to untracked). This also works when editing an existing expense, so it can be made untracked again.
  - The Mô tả field is always shown (the sheet does not change height), but while no category is selected it is greyed out and not editable (`.input.ro`: `background: #f1f5f9; color: var(--muted)`, `disabled`); selecting a category enables it, clearing the category greys it out again and the typed text is not saved for an untracked expense (user decision). Lưu & thêm tiếp keeps the category (possibly none) and date.
  - The new-category tile is only the ＋ icon, no text (keep an `aria-label`); the names under the tiles are centered (a wrapped name centers).
  - The untracked label is now **"Không nguồn gốc"** everywhere (5.1 rows, 5.2, 5.3 legend). The untracked "?" icon tile is a grey filled badge (`background: #E2E8F0; color: #64748b`, no dashed border).
- **Changes:**
  1. `src/screens/S5_0_PeriodDetail/S5_4_ExpenseSheet.tsx`: initial `category` = `existing ? existing.category : null`; delete the `{ key: null, … '?' }` tile from `tiles`; tile `onClick={() => setCategory(category === t.key ? null : t.key)}`; the ＋ tile loses `<span class="n">` (use `aria-label={t('expense.newGoal')}`); update the header comment ("5.5 is this sheet with nothing picked"). `valid` is unchanged.
  2. `src/i18n/locales/vi/common.json`: `noCategory` "Không danh mục" → "Không nguồn gốc". `detail.json`: remove `expense.noCategoryShort`; keep `expense.newGoal` (aria-label only).
  3. `src/styles/components.css`: `.ico.none { background: #E2E8F0; color: #64748b; font-weight: 700; }` (no border); `.cats button { text-align: center; }`.
  4. `src/components/Ico.tsx` comment: "color null = untracked (grey ?)".
- **Remove:** the `noCategoryShort` key and tile; the dashed `.ico.none` style.
- **Tests and docs:** unit/e2e tests that expect Sinh hoạt preselected or tap the "Không DM" tile; add a test that saving with nothing picked stores `category: null` and that tapping the selected tile clears it; `docs/screens.md` rows 5.4/5.5 (5.5 = nothing picked); `CHANGELOG.md`.

## P18. 5.2 untracked category and two-tone Sinh hoạt bar · status: todo
- **Wireframe:** `#s5-2`, `#s5-2b`, `#s5-2c`, and the 5.2 pane of `#s5-1s`; registry line "5.4 / 5.5 no untracked tile" (second half).
- **Behavior:**
  - The Sinh hoạt card's bar has two tones of the theme: **categorized** spending solid (`var(--t-acc)`), **untracked** spending lighter (`color-mix(in srgb, var(--t-acc) 40%, transparent)`), both counted toward the maximum, the same scale as now (largest of maximum and spent). Over the maximum the whole bar is red as today.
  - The goal section lists untracked spending as a category of its own, **last**, after the plain categories (and their thin line; if there are no plain categories the thin line is drawn before it only when there are goals): name "Không nguồn gốc", grey "?" badge, only the amount spent (no target, bar or ring), in the chosen blocks or list view. It is not part of the goal totals, not openable (nothing to edit) and hidden when the untracked amount is 0 (user decision).
  - Plain categories in block view use the same circle icon as a goal's ring (40px in the wireframe, as `.gring`) filled with the category tint, without a progress ring, instead of the larger rounded square.
- **Changes:**
  1. `src/screens/S5_0_PeriodDetail/S5_2_Goals.tsx`: replace the single `<i>` of `.lbar` by two: `width: pct(living.categorized, scale)%` solid and `width: pct(living.untracked, scale)%` lighter (red when `over`: both red). After the `[goals, plain]` lists add an untracked item when `living.untracked > 0`: block `<div class="gtile static">` / list row `<div class="goal static">` (plain `div`, not a button) with `<Ico icon="?" color={null}/>` and `t('common:noCategory')`, `money(living.untracked)`.
  2. `src/components/GoalCard.tsx`: in `GoalTile` for `!g.isGoal` use `<span class="gring plain" style="--pbg: PALETTE[color].bg"><CatIcon color/></span>` instead of `<Ico size="lg">`; the grey one uses `--pbg: #E2E8F0`.
  3. `src/styles/components.css`: `.gring.plain::before { background: var(--pbg); -webkit-mask: none; mask: none; } .gring.plain .mi { position: relative; }`.
- **Remove:** the single-tone bar markup.
- **Tests and docs:** extend `GoalCard.plain.test.ts` (plain tile) and add a test for the untracked entry (shown only when > 0, not clickable); `docs/screens.md` row 5.2; `CHANGELOG.md`.

## P19. 5.3 chart "Mục tiêu" counts untracked spending · status: todo
- **Wireframe:** `#s5-3b`; registry line "5.3 charts" (chart 2).
- **Behavior:** the old chart "Danh mục & không danh mục" (the Sinh hoạt ring against the maximum, Còn lại card and spending-per-day bars) is removed, so 5.3 has two charts: the new calendar (P20) first, this one second. This chart shows each part's share of the total spent: **Sinh hoạt = categorized spending only**, every other category (goal or plain), then **Không nguồn gốc** (untracked, grey `#94A3B8`) as a part of its own. The legend is one column: a category badge (tinted rounded square with the icon, like 5.1) and the name on the left, the amount on the right; **Không nguồn gốc is the last row, set apart by a thin dividing line**; zero parts are not listed. Ring: wider stroke on a white disc (already built); the untracked slice is last, clockwise.
- **Changes:**
  1. `src/domain/calc.ts` `goalSegments`: Sinh hoạt amount `spentOn(p, LIVING)` (not `livingSpent().total`); append `{ key: 'untracked', name: t('common:noCategory'), color: 'slate', amount: spentOn(p, null) }` (the segment color must be `#94A3B8`: add it to the palette if `slate` has another solid); still filtered to amount > 0. The sum of segments still equals `chi(p)`.
  2. `S5_3_Statistics.tsx` `GoalsDetails`: render `.pie-legend` as one column, each row `<Ico … size="sm"/>` + name + `<b>amount</b>`; put `<div class="pie-sep"/>` before the untracked row. Delete `LivingRing`, `LivingDetails`, the `Bars` import and `src/components/Bars.tsx` if nothing else uses it.
  3. `src/styles/components.css`: `.pie-legend { grid-template-columns: 1fr; gap: 10px; font-size: 17px; }` (wireframe 13px / gap 8px), `.pie-sep { height: 1px; background: var(--border); margin: 13px 0; }`, legend badge `.pie-legend .ico { width: 31px; height: 31px; border-radius: 10px; }`; remove `.dot`, `.minibars*` if unused.
  4. i18n `detail.json`: remove `stats.categories`, `stats.livingPerDay`.
- **Remove:** `LivingRing`, `LivingDetails`, `Bars`, `livingPerDay` in `calc.ts` (replaced by P20's helper), the two keys above, their tests.
- **Tests and docs:** `calc.test.ts` (segments: Sinh hoạt 2.850, untracked 250, sum = Chi); `docs/screens.md` row 5.3; `CHANGELOG.md`.

## P20. 5.3 calendar, line graph and "Chỉ tính sinh hoạt" · status: todo
- **Wireframe:** `#s5-3` (all spending), `#s5-3c` (switch on); registry line "5.3 charts" (chart 1). Sample numbers in `screens/sample-data.md` ("5.3 chart 1 calendar").
- **Behavior:** chart 1, named "Chi tiêu theo ngày" (name under the calendar, with a › chevron after it that goes to chart 2), contains, top to bottom:
  - a month label ("Tháng 10/2026"), the weekday row **T2 T3 T4 T5 T6 T7 CN** and the month as a 7-column calendar grid, weeks from Monday; each day cell shows the day number (top left) and the total spent that day (bottom, thousands-dot format like elsewhere), empty when nothing was spent. The columns share the width equally, so the grid stretches with the screen. Today is not marked.
  - **A day whose total reaches the setting "Tô màu khoản chi lớn từ" (`d.settings.largeFrom`, ≥, the same value `ExpenseRow` uses for red amounts) is highlighted red** (cell `#ffe4e6`, border `#fecdd3`, number and amount `var(--expense)`). Confirmed by the user. The rule is the same in the Chỉ tính sinh hoạt view, on that view's totals.
  - under the grid a **line graph** of the period's day totals: straight segments, no point markers, light fill under the line, a baseline, a dashed line at the top labeled with the largest day total (the y scale is that largest day of the whole period), x labels at the days 1, 5, 10, 15, 20, 25, 30 of each month and at the period's first and last day. Days without spending between logged days are 0. For an open period the line ends at the last day that has an entry (the wireframe ends at 26/10; user decision for the open case); a closed period runs to its end day; with no entries yet the graph is empty. The graph scrolls horizontally and bands by month (see P21); with a single month it still scrolls, opening on the latest day.
  - a row **"Chỉ tính sinh hoạt"** with a switch (`.tgl-row` + `.switch`), off by default and not remembered (user decision). On: only Sinh hoạt spending counts (categorized + untracked: `categoryOf(p, e)` is `LIVING` or `null`) in both the calendar and the graph; the graph rescales to its own largest day; the red rule uses the same totals.
- **Changes:**
  1. `src/domain/calc.ts`: replace `livingPerDay` by `dailyTotals(p, { livingOnly })` returning `Map<ISODate, number>` over the period's entries (all expenses, or only `LIVING`/`null` when `livingOnly`), and a small pure `isHotDay(total, largeFrom)`.
  2. New `src/screens/S5_0_PeriodDetail/S5_3_Calendar.tsx` (grid) and `S5_3_DayGraph.tsx` (SVG graph, 21px per day in the app, stroke 2px, label font ≈ 10.5px, never stretched); `S5_3_Statistics.tsx` becomes the two-chart page: chart 1 = calendar + graph + switch, chart 2 = P19's ring and legend. The ‹/› nav buttons stay (chart 1: the chevron after the chart name; chart 2: the round ‹ beside the ring, as now).
  3. `src/styles/components.css` (wireframe values, ×1/0.77 for the app): `.cal-names, .cal { display: grid; grid-template-columns: repeat(7, 1fr); gap: 4px; }`, `.cal-names { text-align: center; font-size: 13px; font-weight: 700; color: var(--muted); }`, `.cal .cd { aspect-ratio: 1 / 1.25; background: #fff; border: 1px solid var(--border); border-radius: 10px; padding: 4px 3px 3px; display: flex; flex-direction: column; align-items: center; justify-content: space-between; }`, `.cal .cd i { font-style: normal; color: var(--muted); font-size: 12px; font-weight: 600; align-self: flex-start; }`, `.cal .cd b { font-size: 12px; letter-spacing: -.3px; }`, `.cal .cd.hot { background: #ffe4e6; border-color: #fecdd3; color: var(--expense); }`, `.line-wrap { background: #fff; border: 1px solid var(--border); border-radius: 12px; margin-top: 18px; }`.
  4. i18n `detail.json` (`stats`): add `daily` "Chi tiêu theo ngày", `livingOnly` "Chỉ tính sinh hoạt", `month` "Tháng {{m}}/{{y}}", `monthShort` "Tháng {{m}}", `weekdayShort` ["T2","T3","T4","T5","T6","T7","CN"].
- **Remove:** `livingPerDay` and its callers, `stats.livingPerDay`.
- **Tests and docs:** unit tests for `dailyTotals` (both modes: all = Chi, living = Sinh hoạt spent) and `isHotDay`; `docs/screens.md` row 5.3; `CHANGELOG.md`.

## P21. 5.3 period over several months: month paging and scrolling graph · status: todo
- **Wireframe:** `#s5-3d` (28/11 view), `#s5-3e` (December view, graph scrolled to the end), `#s5-3v` (mid vertical swipe). Example period 28/11/2026 → 28/12/2026, numbers in `sample-data.md` ("Calendar over two months").
- **Behavior:**
  - A period can cover several months. The calendar shows **one month at a time**; swiping **up or down** on the calendar changes the month (the frames draw no arrow buttons). The swipe is sticky to the finger (mechanics in P22, here vertical): while held, the end of one month and the start of the next show together; on release it settles on the nearer month, or on the next/previous one after a quick flick. A period inside one month has nothing to swipe to.
  - Months offered: from the period's start month to its end month; for a period without an end date, to the month of today (user decision; no future month). The calendar opens on the month of today if it is inside the period, else on the period's last month.
  - **The calendar only cares about the current period:** every day outside `start … end` (an open period has no end) is greyed out and empty, even if entries of another period exist on it (cell `background: #e8ecf0; opacity: .55`, number `#a3adba`, no amount). Months of six weeks use slightly shorter cells (aspect ratio 1/1.02) so they fit.
  - The **graph does not follow the calendar's month**: it spans the whole period and scrolls horizontally (a drag on it scrolls it; it does not switch the chart), opening on the latest logged day. Each month sits on its own background, **two tones alternating** (plain, then `color-mix(in srgb, var(--t-acc) 10%, transparent)`), with the month name ("Tháng 11", "Tháng 12") on top, **centered on the part of that month currently in view**. The y scale is the largest day of the whole period. The switch row applies to both calendar and graph.
- **Changes:**
  1. `src/domain/calc.ts`: `monthsOf(p, today)`; reuse `inPeriod` from `domain/entries.ts` for the grey rule (start ≤ date and, when there is an end, date ≤ end).
  2. `S5_3_Calendar.tsx`: a vertical pager over the month list (P22 component, `axis: 'y'`); `S5_3_DayGraph.tsx`: horizontally scrollable container (`scrollLeft` initially at the latest day), month bands as `rect`s plus labels positioned from the scroll offset.
  3. Styles per the wireframe: `.cal-month { text-align: center; font-weight: 700; font-size: 16px; }`, `.cal .cd.off`, `.lscroll { overflow-x: auto; border-radius: 8px; }`, the two band tones above.
- **Remove:** nothing beyond P20.
- **Tests and docs:** unit tests for `monthsOf` (one month, two months, open period) and for the grey rule (an entry of another period on an outside day is not shown); `docs/screens.md` row 5.3; `CHANGELOG.md`.

## P22. Sticky swipe between tabs and between charts · status: todo
- **Wireframe:** `#s5-1s` (5.0 Ghi chép ↔ Mục tiêu), `#s5-3s` (5.3 chart 1 ↔ chart 2); the vertical month swipe of P21 uses the same mechanics. Registry lines "5.0 swipe between tabs", "5.3 swipe between charts".
- **Behavior:**
  - On 5.0 swiping left/right on the page switches between Ghi chép and Mục tiêu, besides the bottom-bar buttons. On 5.3 swiping left/right switches between the two charts, besides the ‹ › buttons.
  - **The page sticks to the finger:** while the finger is down, both tabs/charts are visible side by side, moved with the finger, so at the midpoint half of each shows. On release it settles on the nearer one, or on the other after a quick flick (velocity), with a short animation (0.2–0.3 s, like the existing page slides). Dragging past the first/last page resists (rubber-band) and returns.
  - **What stays fixed:** on 5.0 the header, the summary card and the bottom bar (including ＋) do not move; only the area between the summary card and the bottom bar moves. On 5.3 only the area under the header moves. The bottom-bar highlight changes to the tab it settles on.
  - Direction lock: a drag becomes horizontal only when |dx| > |dy| after about 8px; otherwise the page scrolls vertically as now. The 5.3 graph has its own horizontal scroll: a drag that starts on it scrolls the graph and does not switch the chart. The 5.0 tab swipe is disabled while a sheet or dialog is open.
  - The route stays the source of truth: when it settles on the other tab the app navigates (replace) to `/periods/:id/goals|log` exactly as the bottom bar does; both tab contents are mounted while dragging.
- **Changes:**
  1. New `src/components/SwipePager.tsx` (pointer events on the container, `touch-action: pan-y` for the horizontal one, `axis` prop `'x' | 'y'`, `index`, `onSettle(i)`, panes side by side in a flex track moved with `transform: translate3d`, writing the transform from a ref instead of re-rendering per move).
  2. `S5_0_PeriodDetail.tsx`: render `<SwipePager>` with the Logging and Goals panes under the (fixed) `SummaryCard`; keep the `tab-in` slide for bottom-bar taps or reuse the pager's animated settle for both. `S5_3_Statistics.tsx`: replace the 50px touch handler and the `.slide` carousel by the pager.
  3. Wireframe geometry for the mid-swipe pictures: `.swipe { overflow: hidden; margin: 0 -12px } .swipe .track { display: flex; width: 200%; transform: translateX(-20%) } .swipe .pg { flex: 0 0 50%; padding: 0 12px }` (the frames show 40% of the way to the second page).
- **Remove:** the touchstart/touchend 50px handler in `S5_3_Statistics.tsx`.
- **Tests and docs:** unit test the settle decision (distance and velocity thresholds) as a pure function; Playwright touch swipe if the setup allows; `docs/screens.md` notes for 5.0 and 5.3; `CHANGELOG.md`.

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
