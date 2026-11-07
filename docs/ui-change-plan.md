# UI change plan

Based on: UI commit `bb1bd00` (daily-expense-ui) · wireframe commit: the one recorded in `daily-expense-ui/docs/wireframe-sync.md` (daily-expense-prototype) · 2026-11-07
How to use: implement the items in the suggested order; each is independent unless it names a dependency. When an item is done, tell the user, so the next run of the skill marks it implemented and removes it from the wireframe's planned list.
Sizes: phone frames (`wireframes.html`) are the app scaled by 0.77 (`wireframe px / 0.77`). The desktop page `wireframes-desktop.html` is drawn at the app's real size (1440 × 900), so its CSS values are app px as they are; `wireframes.html` only shows it scaled. Colors, ratios and texts are exact.
Theme tokens: the desktop mockup uses its own variable names; in the app use the theme tokens of `src/styles/tokens.css`: mockup `--acc` → `--t-acc`, `--acc-l` → `--t-acc-l`, the `--g1`/`--g2` gradient → `--t-card`, `--ink` → `--text`, `--mute` → `--muted`, `--line` → `--border`, `--exp` → `--expense`, `--inc` → `--income`. The mockup's six theme swatches are illustrative: use the app's themes (`components/themes.ts`).
Rules behind every desktop item: `docs/screen-registry.md` → "Desktop layout (≥ 1024px, mouse)" (the user's decisions with reasons). Read it with the item.

## Order and dependencies
1. P24 themed date picker (phone first; independent). Its desktop popover mode needs `useLayout` (P25) and the popover of P26; if those are not built yet, ship the phone sheet and add the popover with P26.
2. P25 desktop shell and look: the base for P26–P30.
3. P26 dialogs and popovers on desktop (needs P25).
4. P27 period page frame and goals panel (needs P25, P26).
5. P28 the desktop sheet for Chi tiêu / Thu nhập (needs P27; uses the pickers of P24 and P26).
6. P29 Mục tiêu and Thống kê tabs (needs P27).
7. P30 the other pages on desktop: 4.0 (+2.0), 7.0, 6.0 (+6.4), 8.x (needs P25, P26).
The phone layout must not change in P25–P30: every desktop rule lives behind `useLayout() === 'desktop'` or in `desktop.css` (`@media (min-width:1024px) and (pointer:fine)`).

## P24. Themed date picker (phone and desktop) · status: todo
- **Wireframe:** `#s5-4d` (phone, stacked sheet); desktop `#d5-1d`, `#d4-1`; registry line "Themed date picker, phone and desktop".
- **Behavior:**
  - Every date field (`components/DateField.tsx`: 4.1 Ngày bắt đầu, 5.4, 5.9, 5.10) opens the app's own month calendar; the native `<input type="date">` and `showPicker()` go away. The field keeps its look (calendar icon, dd/MM/yyyy, ▾ caret, `bad` state).
  - Calendar: header ‹ "Tháng {m}/{yyyy}" ›; weekday row T2 T3 T4 T5 T6 T7 CN (Monday first); the chosen day filled with `--t-acc` and white text; today ringed (1.5px inset `--t-acc`, text `--t-acc`, bold); days outside [min, max] in `#cbd5e1`, not selectable; footer button "Hôm nay" (disabled when today is out of range). Range unchanged: the `min`/`max` the screens already pass (R3.5).
  - Phone: tapping the field opens a second sheet stacked on the open one (`<Sheet stack>`), title = the field's label ("Ngày"; 4.1: "Ngày bắt đầu"). Tapping a day picks it and closes; ✕ or tapping the dim closes unchanged. ‹ › change the month.
  - Desktop (with P25/P26): a popover under the field (above it when there is no room below), 280px wide; arrows move the day (±1 / ±7), PageUp/PageDown the month, Enter picks, Esc closes; Enter, Space or ↓ on the field opens it.
- **Changes:**
  1. `src/components/DateField.tsx`: replace the hidden native input with a button that opens `DatePicker`; keep the props (`value, min, max, onChange, bad`) so the four screens need no change.
  2. New `src/components/DatePicker.tsx`: the month grid (pure; month math with `date-fns`, which the repo already has), rendered in `Sheet stack` on the phone and in the P26 popover on desktop.
  3. Styles (`components.css`), phone sizes from `#s5-4d` ÷ 0.77: day cell height 39px, radius 10px, font 15.5px/500; weekday 12px/700 `--muted`; header title 17px/700; nav buttons 34px; footer link 15px/600 `--t-acc`, top border `--border`. Desktop sizes as in `wireframes-desktop.html` (`.dpick`, `.dp-*`): cell 32px, radius 8px, 13px.
  4. i18n `common.json`: add `date.today` = "Hôm nay", `date.month` = "Tháng {{m}}/{{y}}", `date.weekdays` = ["T2","T3","T4","T5","T6","T7","CN"]; `date.none` = "Không có" (only used by an optional date; none in the app yet).
- **Remove:** the native input, `showPicker`, and the `.date-field input` CSS that hid it.
- **Tests and docs:** unit test for the month grid (Monday-first offset, days out of range disabled, month change); update e2e steps that typed into the native date input (if any). `CHANGELOG.md`: Changed: chọn ngày bằng lịch theo giao diện của app.

## P25. Desktop shell, sidebar and look · status: todo
- **Wireframe:** `#d5-1` (sidebar), `#d5-1c` (collapsed); registry "Desktop layout" → When, Shell, Look and feel, Left out of the first version, Defaults.
- **Behavior:**
  - Desktop = `(min-width:1024px) and (pointer:fine)`; anything else keeps today's phone layout. Same routes, data, texts.
  - No header bar and no bottom bar on desktop. A sidebar (232px; collapsed 68px, animated) on the left, the page fills the rest at full width (no 430px column).
  - Sidebar from top: app logo + "Sổ chi tiêu" (click → the active period's 5.0, the `/` route); Ghi chép (→ `/periods`), Tiết kiệm (→ `/savings`), Cài đặt (→ `/settings`, no period); section title "Kỳ"; the 6 most recent periods as equal rows on a thin vertical timeline (dot, name 13.5px/600 with ellipsis, below it the dates 11.5px muted as "01/09 – 30/09", the open period "01/10 – nay"); the open period's dot is filled `--t-acc` and pulses, its dates in `--t-acc`; others a hollow grey dot; the period on screen has a `--t-acc-l` background and `--t-acc` name; then "Xem tất cả ({{count}}) ›" → `/periods`. At the bottom: the user card (initial, name, username, sign-out icon → the existing sign-out dialog) and under it the row "Thu gọn" (icon: a bar + ‹) that collapses the sidebar; collapsed: icons only, the period list becomes one theme tile with a calendar icon and a pulsing dot (→ the open period), the bottom row shows only the icon flipped (›) with tooltip "Mở rộng". The collapsed state is kept while the app is open.
  - `/menu` (2.0) on desktop redirects to `/periods` (its content lives in the sidebar and P30's 4.0).
  - Look: page background = theme tint gradient plus a faint "+" pattern in `--t-acc` at 14% opacity on a 46px grid (as on the phone pages); scrollbars themed (11px, transparent track, thumb `--t-acc` at 32%, 60% on hover, 100% while dragged, rounded; Firefox `scrollbar-width:thin` + `scrollbar-color`); `user-select:none` on everything except inputs, textareas and content being edited; native `title` tooltips only on icon-only controls and in the collapsed sidebar (never repeating visible text); pages fade in (opacity + 10px rise, .3s) instead of the phone's sideways slide; buttons and cards lift 1–3px on hover.
  - Not in this version: Ctrl K palette, `?` shortcut list, G-then-letter page keys, Ctrl Z.
  - Toasts, the update notice and the error screens are the phone ones, centred in the content area.
- **Changes:**
  1. New `src/layout/useLayout.ts` (`matchMedia` listener → `'phone' | 'desktop'`).
  2. New `src/layout/DesktopShell.tsx` and `src/layout/Sidebar.tsx`; `App.tsx` `Gate`: signed-in + desktop → `DesktopShell` around `AnimatedRoutes` (fade instead of slide); signed out keeps `AuthRoutes` (P30 styles 8.x).
  3. `components/Header.tsx`: on desktop render only the title as a page heading (h1, 24px/800, no back arrow, no ☰); 5.0 uses its own bar (P27). `components/BottomBar.tsx`: render nothing on desktop.
  4. Store: `sidebarCollapsed` (not persisted, like `toggles`).
  5. `src/styles/desktop.css` (imported after `components.css`) for all desktop rules; values from `wireframes-desktop.html` (`#side`, `.plist`, `.pitem`, `.pmini`, `.colrow`, `.cbi`, `#main` background, scrollbar rules, `.pg`).
  6. i18n `common.json`: add `side.periods` = "Kỳ", `side.all` = "Xem tất cả ({{count}})", `side.collapse` = "Thu gọn", `side.expand` = "Mở rộng", `side.now` = "nay". Reuse existing keys for Ghi chép / Tiết kiệm / Cài đặt / Đăng xuất.
  7. `routes.tsx`/`App.tsx`: `/menu` → `Navigate('/periods')` when desktop.
- **Tests and docs:** Playwright project with a 1440 × 900 desktop viewport: sign in lands on 5.0 with the sidebar; sidebar links; collapse; `/menu` redirect. `docs/screens.md`: a note under the table that ≥ 1024px with a mouse uses the desktop layout (`src/layout/`), and the sidebar replaces 2.0. `CHANGELOG.md`: Added: giao diện máy tính.

## P26. Dialogs and popovers on desktop · status: todo
- **Wireframe:** `#d4-1`, `#d5-6`; registry "Sheets and dialogs".
- **Behavior:** on desktop every `Sheet` is a centred dialog (420px wide, radius 16px, pops in) with the same title, fields and buttons; Esc closes it; Enter presses the primary button (already the case). Dialogs (`Dialog`) are centred too. Menus and popovers (period switch, ⋯, row menu, category picker, date picker) open under their anchor (above when no room), without a dim backdrop; a click outside or Esc closes them; they can open on top of a dialog.
- **Changes:**
  1. `components/Sheet.tsx`: desktop mode via `useLayout` (class `sheet dlg-mode`, no grab bar).
  2. New `components/Popover.tsx` (portal, anchor rect, flip up, outside click / Esc, its own layer above dialogs).
  3. New `components/CategoryPicker.tsx` (used by P28): a field showing the category tile, name and ▾; opens a popover list (each category's `Ico` tile + name, ✓ on the current one), filtered by typing; ↑/↓, Enter or Tab chooses, Esc closes it only. Order: Sinh hoạt, the period's categories (as the 5.4 tiles), Không nguồn gốc last.
  4. Desktop CSS values: `.modal`, `.pop`, `.picker`, `.fld`, `.fld.pick` in `wireframes-desktop.html`.
- **Tests and docs:** e2e on desktop: open 4.1 as a dialog, Esc closes it.

## P27. Period page on desktop: bar, totals, tabs, goals panel · status: todo
- **Wireframe:** `#d5-1`, `#d5-1c`, `#d5-1g`; registry "Period page 5.0", "Goals panel".
- **Behavior:**
  - The page fits the window (no page scroll): one line with the title ▾ (popover with the recent periods and "Xem tất cả"), the dates ("01/10/2026 → chưa kết thúc"), the chip "Chỉ xem" for a past period, the tabs and ⋯ at the right (Sửa kỳ — active period only —, "Cài đặt cho kỳ này" → `/settings?period=<id>`, Xóa kỳ: the existing actions). Under it one row of four totals, 44px high, label left and value right: Còn lại (on `--t-card`, value 24px), Thu (+, `--income`), Chi (−, `--expense`), Số dư (all 20px/700). Then the tab content filling the rest.
  - Tabs: "Chi tiêu {{n}}" and "Thu nhập {{n}}" (= route `/log` with the period's toggle `exp` / `inc`), "Mục tiêu" (`/goals`), "Thống kê" (`/stats`, shown inside 5.0 on desktop instead of the phone page). A 3px underline slides to the active tab; the content slides 28px in the direction of the tab.
  - Chi tiêu tab: the sheet (P28) and the goals panel (300px) side by side, always the same height. Goals panel: Sinh hoạt card (amount spent incl. untracked, "/ max" where the max is a dashed, clickable value edited in place; two-tone bar; "Còn {{x}}" or "Vượt {{x}}" · "không nguồn gốc {{y}}") and the goals card (each goal: tile, name, "✓" if done, spent "/ target" with the target edited in place, bar red over / green met / amber under; a pencil on hover opens 5.6; free space below the list is a dashed "＋ Danh mục" button → 5.6 create). Hovering a goal does not highlight rows. Inline edits: Enter or leaving saves, Esc cancels; a past period has no editing. The toolbar's panel button (target icon) collapses the panel (kept while the app is open); below 1100px the panel is hidden. Thu nhập tab: the panel shows the savings fund (`fundBalance`) with "Gửi +… · Rút −…" and a link to Tiết kiệm.
- **Changes:**
  1. `S5_0_PeriodDetail.tsx`: on desktop render `desktop/PeriodBar.tsx` + `desktop/TotalsRow.tsx` + the tab content instead of `Header`/`SummaryCard`/`SwipePager`/`BottomBar`; sheets keep opening the same components (dialogs via P26).
  2. `routes.tsx`: `/periods/:id/stats` renders `S5_0_PeriodDetail` with the Thống kê tab on desktop (`S5_3_StatisticsPage` on the phone).
  3. New `desktop/GoalsRail.tsx`: saves through `saveLiving` and `saveGoal` (same rules as 5.6).
  4. Store: `railHidden` (not persisted).
  5. i18n: reuse `detail.json` / `common.json` keys; add `detail.tab.expenses` / `tab.incomes` / `tab.stats` only if the existing `log.expenses`, `log.incomes`, `card.stats` cannot be reused; add `detail.rail.addCategory` = "Danh mục", `detail.rail.left` = "Còn {{amount}}", `rail.over` = "Vượt {{amount}}", `rail.untracked` = "không nguồn gốc {{amount}}" (check `S5_2_Goals` keys first and reuse).
- **Tests and docs:** desktop e2e: tabs switch routes; the panel hides and shows; a target edited in place updates 5.2. `docs/screens.md`: 5.3 opens as a tab on desktop.

## P28. Desktop sheet for Chi tiêu / Thu nhập (inline add and edit) · status: todo
- **Wireframe:** `#d5-1`, `#d5-1b`, `#d5-1d`, `#d5-1h`, `#d5-1e`, `#d5-1f`, `#d5-9`; registry "Sheet", "Adding", "Editor look", "Editing and deleting".
- **Behavior:**
  - Toolbar: filter box "Lọc mô tả…" (matches description and category name; Esc clears; key "/" focuses it), category chips "Tất cả" + the categories used (one line, scrolls sideways without a bar), "＋ Thêm khoản chi" / "＋ Thêm khoản thu" (primary), the panel toggle.
  - Columns Ngày (132px) | Mô tả | Số tiền (130px, right) | Danh mục (200px; "Loại" on Thu nhập). Days newest first, inside a day by creation time newest first (`groupByDay`). The day cell spans the day's rows and stays visible while they scroll (sticky under the header): calendar leaf 36px wide (month strip "Th{{m}}" 9px/600 on `--t-acc-l`, today's strip filled `--t-acc` with white text; day number 15px/600), beside it the weekday (12.5px muted) and the day total (13px/500, `--text`). 2px line between days in `--t-acc` at 30%. Header row sticky; footer row "Tổng" (label in Mô tả, amount in Số tiền) sticky at the bottom: sum of the rows shown.
  - Row: description (empty → the category name, muted; untracked → "Không nguồn gốc" muted), amount (expenses ≥ the period's `largeFrom` in `--expense`, others `--text`; incomes `--income`; Gửi tiết kiệm negative), category tile + name. Hover tints the row; a small × appears at the end of the Danh mục cell (delete).
  - Add: the row "＋ Thêm khoản chi" is always shown above the first row (hidden only while a new row is open at the top); it, the toolbar button and N open a new row at the top of today. Hovering a day turns its total into "＋ Thêm" (adds at the top of that day). Insert line: within 8px of a row border (not in the Ngày column) a 2px `--t-acc` line with a ⊕ at its left end appears; its click opens a new row there, in the day of the row under the pointer (top edge = above, bottom edge = below); not on the top edge of the newest row, not while a new row or cell edit is open, not in a past period. Right-click menu also has "Thêm dòng phía trên" / "Thêm dòng phía dưới".
  - New row: tinted `--t-acc` 7%, 3px `--t-acc` bar on the left, slides in. Fields: Mô tả (placeholder "Mô tả"), Số tiền (digits only, thousands dots while typing, right aligned, bold), Danh mục (`CategoryPicker`, default = the category of the last entry), and for a row at the top of today a date field in the day cell (P24 picker, from the period start; changing it moves the row). Enter on Mô tả → Số tiền; Enter on Số tiền or on the closed picker saves (amount > 0) and opens the next new row in the same place; Tab moves; Esc cancels; an empty new row is dropped when focus leaves it. Once saved, the entry takes its place by creation time (top of its day). Save through `saveExpense` / `saveIncome` / `saveTransfer` exactly like 5.4 / 5.9 / 5.10 (a withdrawal the fund cannot cover is refused with 5.10's message as a toast).
  - Edit: one click on a cell edits it in place (cursor at the end, nothing selected); a click on Danh mục opens the picker; clicking another cell saves the current one first (on mousedown); Enter saves; Esc cancels and leaves the cell selected; arrows move between cells; Enter or F2 edit the selected cell with its value selected; typing replaces the value; Del deletes with the existing undo toast (Hoàn tác). Right-click: Thêm dòng phía trên, Thêm dòng phía dưới, Sửa mô tả, Sửa số tiền, Đổi danh mục, Xóa dòng.
  - Past period: no add row, no insert line, no ×, no editing, no right-click menu.
- **Changes:**
  1. New `S5_0_PeriodDetail/desktop/LogSheet.tsx` (+ `NewRow.tsx`, `InsertLine.tsx`, `RowMenu.tsx`), rendered by the Chi tiêu / Thu nhập tabs on desktop; the phone `S5_1_Logging.tsx` stays as it is. Share grouping and totals with the phone (`groupByDay`, `expenseDayTotal`, `incomeDayTotal`).
  2. New `hooks/useSheetKeys.ts` (cell focus, arrows, Enter/F2/Del/Esc, N, "/").
  3. Styles from `wireframes-desktop.html`: `table.sheet`, `.dayin`, `.dtile`, `.dmeta`, `.dayadd`, `tr.ghost`, `.insline`, `tr.draft`, `.fld`, `.rowx`, `tfoot`.
  4. i18n `detail.json`: add `sheet.filter` = "Lọc mô tả…", `sheet.all` = "Tất cả", `sheet.addExpense` = "Thêm khoản chi", `sheet.addIncome` = "Thêm khoản thu", `sheet.add` = "Thêm", `sheet.total` = "Tổng", `sheet.col.day` = "Ngày", `sheet.col.desc` = "Mô tả", `sheet.col.amount` = "Số tiền", `sheet.col.category` = "Danh mục", `sheet.col.kind` = "Loại", `sheet.kind.income` = "Thu nhập", `sheet.kind.deposit` = "Gửi tiết kiệm", `sheet.kind.withdraw` = "Rút tiết kiệm", `menu.insertAbove` = "Thêm dòng phía trên", `menu.insertBelow` = "Thêm dòng phía dưới", `menu.editDesc` = "Sửa mô tả", `menu.editAmount` = "Sửa số tiền", `menu.editCategory` = "Đổi danh mục", `menu.deleteRow` = "Xóa dòng", `sheet.month` = "Th{{m}}". Reuse existing keys where the same text exists (e.g. "Không nguồn gốc", "Mô tả", "Số tiền").
- **Tests and docs:** unit: amount parsing (digits only), insert line day choice; desktop e2e: add a row with keyboard (N, type, Enter, Enter), edit a cell with one click, delete with Del and undo, add on an older day with the insert line. `docs/screens.md`: on desktop 5.4 / 5.9 / 5.10 are edited inline in the sheet (the sheets stay for the phone).

## P29. Mục tiêu and Thống kê tabs on desktop · status: todo
- **Wireframe:** `#d5-2`, `#d5-3`; registry "Thống kê tab".
- **Behavior:** Mục tiêu: Sinh hoạt card across the top (spent incl. untracked / max, two-tone bar, "Không nguồn gốc {{y}}"), then a card grid (min 260px per card): tile, name, "Hoàn thành" chip if done, spent / target (target edited in place), bar; hover shows ✓ (toggle done), pencil (5.6), delete (5.7); last card dashed "＋ Danh mục mới". Thống kê: two columns, left the calendar (chart 1, with the Chỉ tính sinh hoạt switch), right the day graph (hover: crosshair, value, and the matching calendar day outlined) and the share per category. Legend rule: the name column is as wide as the longest name up to 200px; a longer name wraps and its next line starts under the text, not under the icon; the bars take the rest. Thống kê is available for past periods too.
- **Changes:** `S5_2_Goals.tsx` and `S5_3_Statistics.tsx` keep their logic; desktop layout through CSS in `desktop.css` (grid / two columns) plus the legend markup change (icon and name in one flex box with the icon `flex:none`, the grid column `fit-content(200px)`; this markup is fine for the phone too). Existing swipe pagers for the charts are not used on desktop (charts side by side).
- **Tests and docs:** desktop e2e: Thống kê tab shows the calendar and the graph without paging.

## P30. Other pages on desktop: 4.0 (+2.0), 7.0, 6.0 (+6.4), 8.x · status: todo
- **Wireframe:** `#d4-0`, `#d7-0`, `#d6-0`, `#d8-0`; registry "4.0 on desktop", "7.0", "6.0 + 6.4", "8.0 + 8.1".
- **Behavior:**
  - 4.0: heading "Xin chào, {{name}}" (click the name or the pencil to rename in place: Enter saves, Esc cancels, same save as 2.1) and "＋ Tạo kỳ mới" (→ 4.1 dialog); no summary cards; a table of all periods grouped by year (Kỳ, Thời gian, Thu, Chi, Khoản; the open period with the chip "Đang mở"); a year header collapses its rows in place (no re-render); rows slide in one after another; hover shows Mở, Sửa (4.1), Đóng kỳ (4.3, open period only), Xóa (4.2); a row click opens the period.
  - 7.0: total wealth (bar, "Số dư x% · Tiết kiệm y%"), the period card and the fund card side by side; transfers as a table (Ngày, Kỳ, Loại "Gửi vào" / "Rút ra", Số tiền), newest first, "Số dư ban đầu" last with its amount edited in place (7.1 rules); no adding here; a row click opens its period on the Thu nhập tab.
  - 6.0: the same groups and rule as the phone (P23): Cài đặt cho kỳ hiện tại only when opened with `?period=`; a left list jumps to the groups; values edited in place instead of 6.1 (Enter saves, Esc cancels); theme picker 6.4 as a grid inside the page (the app's themes), a click applies at once; Email edited in place (same request as 8.3); Đổi mật khẩu → 8.2 dialog; Đăng xuất → the existing dialog; Nhập dữ liệu also accepts a dropped .json file (then 6.2); version at the bottom.
  - 8.0 / 8.1: split screen: left the theme gradient with the logo and the line "Ghi chi tiêu nhanh như một bảng tính." over a small totals card; right the form with a two-way switch Đăng nhập / Tạo tài khoản (8.0 and 8.1 keep their routes `/` and `/signup`; the switch navigates). Enter submits.
- **Changes:** `S4_0_Periods.tsx`, `S7_0_Savings.tsx`, `S6_0_Settings.tsx` (+ `S6_4_ThemePage.tsx` content reused inside 6.0), `S8_0_SignIn.tsx`, `S8_1_SignUp.tsx`: desktop markup or CSS behind `useLayout`; saves reuse the existing functions and sheets' logic. i18n: add `home.hero` = "Ghi chi tiêu nhanh như một bảng tính." (auth.json) and table headers `periods.col.name` = "Kỳ", `periods.col.dates` = "Thời gian", `periods.col.count` = "Khoản", `periods.open` = "Đang mở", `savings.col.*` = "Ngày", "Kỳ", "Loại", "Số tiền" (reuse where the text exists).
- **Tests and docs:** desktop e2e: 4.0 year collapse keeps the page, 7.0 row opens the period on Thu nhập, 6.0 theme click applies, sign in on the split screen. `docs/screens.md`: on desktop 2.0 is replaced by the sidebar and 4.0; 6.1 and 6.4 are inside 6.0; 8.0/8.1 share one page.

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
