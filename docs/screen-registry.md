# Screen registry

The index of all screens, kept in step with the 2.0 web app (`daily-expense-ui/docs/screens.md` is the source). **The picture is at `wireframes.html#<anchor>` (repo root).**

## Naming convention (D28)
`<number>.<sub_number>. <Name>`: the number is a main page and `.0` is the page itself. Sub-numbers are its tabs, sub-pages, sheets and dialogs, with tabs first. Numbers are stable, and retired numbers are never reused.

## Screens

| # | Name | Vietnamese | Type | Anchor |
|---|---|---|---|---|
| **2.0.** | Home (menu, `#/menu`) | Xin chào, (name) | Page | `#s2-0` |
| 2.1. | Edit Name | Đổi tên | Sheet | `#s2-1` |
| **4.0.** | Periods | Ghi chép | Page | `#s4-0` |
| 4.1. | Create / Edit Period | Tạo kỳ mới / Sửa kỳ | Sheet | `#s4-1`, `#s4-1b` |
| 4.2. | Delete Period | Xóa kỳ “…”? | Dialog | `#s4-2` |
| 4.3. | Close Period | Đóng kỳ “…”? | Dialog | `#s4-3` |
| **5.0.** | Period Detail (the first page) | (period name) | Page, bottom bar (Ghi chép · ＋ · Mục tiêu) | `#s5-0m`, `#s5-0p` |
| 5.1. | Logging | tab Ghi chép | Tab | `#s5-1`, `#s5-1b` |
| 5.2. | Goals | tab Mục tiêu | Tab | `#s5-2`, `#s5-2b`, `#s5-2c` |
| 5.3. | Statistics | Thống kê | Page (opened from the 5.0 summary card) | `#s5-3`, `#s5-3c`, `#s5-3b` |
| 5.4. | Add / Edit Expense | Thêm / Sửa khoản chi | Sheet | `#s5-4`, `#s5-4d` (date picker, planned) |
| 5.5. | Add Untracked Expense | Thêm khoản chi (Không DM) | Variant of 5.4 | `#s5-5` |
| 5.6. | Add / Edit Category | Thêm / Sửa danh mục (switch Đặt làm mục tiêu) | Sheet | `#s5-6`, `#s5-6b`, `#s5-6c`, `#s5-6d` |
| 5.7. | Delete Category | Xóa danh mục “…”? | Dialog | `#s5-7` |
| 5.9. | Add / Edit Income | Thêm / Sửa thu nhập | Sheet | `#s5-9` |
| 5.10. | Savings Transfer | Tiết kiệm (Gửi vào / Rút ra) | Sheet | `#s5-10`, `#s5-10b` |
| **6.0.** | Settings | Cài đặt | Page | `#s6-0` (from the menu), `#s6-0p` (open period), `#s6-0q` (past period) |
| 6.1. | Edit Setting | (setting name) | Sheet | `#s6-1` |
| 6.2. | Import Data | Nhập dữ liệu ngày …? | Dialog | `#s6-2` |
| 6.4. | Theme | Chủ đề | Page | `#s6-4`, `#s6-4b` |
| **7.0.** | Savings | Tiết kiệm | Page | `#s7-0`, `#s7-0b` |
| 7.1. | Base Savings | Số dư ban đầu | Sheet | `#s7-1` |
| **8.0.** | Sign In | Đăng nhập | Page | `#s8-0`, `#s8-0b` |
| 8.1. | Sign Up | Tạo tài khoản | Page | `#s8-1` |
| 8.2. | Change Password | Đổi mật khẩu / Đặt mật khẩu mới | Sheet; page when forced | `#s8-2`, `#s8-2b` |
| 8.3. | Email | Email | Sheet | `#s8-3` |

Not numbered (drawn at the end of `wireframes.html`): the toast (`#toast`), the update notice (`#upd`), the sign-out dialog (`#s6-3`) and the error screens (`#err-boot`, `#err-crash`).

### Desktop frames (planned, section "Desktop" of `wireframes.html`)
Live embeds of `wireframes-desktop.html` (1440 × 900 shown at 0.77); the state of each frame is in the query after the route.

| Screen | Desktop anchor | `wireframes-desktop.html#/…` |
|---|---|---|
| 5.0 / 5.1 Chi tiêu | `#d5-1` | `period` |
| 5.0 sidebar and goals collapsed | `#d5-1c` | `period?col=1&rail=0` |
| 5.1 hover (insert line ⊕, ×, day ＋ Thêm) | `#d5-1b` | `period?hover=1` |
| 5.4 inline new row | `#d5-1d` | `period?draft=1` |
| 5.4 row inserted between entries | `#d5-1h` | `period?ins=1` |
| 5.4 inline cell edit | `#d5-1e` | `period?edit=1` |
| 5.1 row menu (right-click) | `#d5-1f` | `period?dlg=ctx` |
| 5.0 past period | `#d5-1g` | `period?pk=sep` |
| 5.9 Thu nhập tab | `#d5-9` | `period?tab=inc` |
| 5.2 Mục tiêu tab | `#d5-2` | `period?tab=goals` |
| 5.3 Thống kê tab | `#d5-3` | `period?tab=stats` |
| 5.6 as a dialog | `#d5-6` | `period?tab=goals&dlg=cat` |
| 2.0 + 4.0 Periods | `#d4-0` | `periods` |
| 4.1 as a dialog | `#d4-1` | `periods?dlg=newperiod` |
| 7.0 Savings | `#d7-0` | `savings` |
| 6.0 + 6.4 Settings (opened from ⋯) | `#d6-0` | `settings?per=1` |
| 8.0 + 8.1 Sign in / up | `#d8-0` | `login` |


## Retired numbers
- **1.0. Welcome**: removed in 2.0 (a new account goes from 8.1 straight to 2.0; the first period is created automatically).
- **1.1. Your Name**: removed in 2.0 (the name defaults to "Bạn", changed on 2.0 via the pencil).
- **3.0. Overview**: merged into 7.0. Savings in 2.0 (the total wealth, bar and active-period card moved to the top of 7.0).
- **5.8. Living Expense**: merged into 5.3. Statistics (D43).
- Before D43, 5.1 was "Spending" and 5.3 was "Income". Both are now part of 5.1. Logging, and 5.3 was reassigned to Statistics in that one-time renumbering.

## Baseline and planned changes (wireframe ahead of the UI)
**UI baseline:** commit `0d3c300` of `daily-expense-ui` (07/11/2026). See what the UI changed since: `git log --oneline 0d3c300..HEAD -- src docs/screens.md` in the UI repo. The `sync-wireframe` skill updates this line and the header of `wireframes.html`.

Planned changes, one line each:
- **Desktop layout (≥ 1024px, mouse)** → built in the UI by P25–P31 (open decisions: ui-change-plan.md, "Open for the user"); kept as the record of the desktop rules (`wireframes-desktop.html`, frames `#d4-0` … `#d8-0` listed above; design made 07/11/2026 in a temp mockup with the user, promoted here). A responsive layout of the same app, NOT a separate UI: same routes, store, domain save functions, i18n texts, themes, Material icons (`Icon.tsx` paths) and palette; desktop-only code only lays out and calls the existing save functions. Rules, each decided by the user (07/11/2026; where a point was my recommendation, the user accepted it):
  - **When (recommendation accepted):** `(min-width: 1024px) and (pointer: fine)`; below it, and on touch devices of any size, the phone layout. Inside desktop, the goals panel is hidden below about 1100px width (mockup value).
  - **Shell:** no header bar (user: vertical space is scarce on desktop, avoid scrolling). Sidebar: app icon + name (click → the active period's 5.0), Ghi chép (→ 4.0), Tiết kiệm, Cài đặt, section "Kỳ": the 6 most recent periods as rows of ONE size on a thin vertical timeline (user, 07/11/2026: the big gradient card for the open period and the tiny rows below it looked unbalanced). Each row: a dot on the line, the name (13.5px, semi-bold, ellipsis if long) and below it the dates in small muted text ("01/09 – 30/09"; the open period shows "01/10 – nay"). The open period is the top row: a filled theme dot that pulses and its dates in the theme colour; the others have a hollow grey dot. The period on screen has a tinted background and theme-coloured name; hover tints the row, nudges it right and turns the dot theme-coloured. Then "Xem tất cả (n)" → 4.0; the user and sign-out, and under them a dedicated "Thu gọn" row (icon |‹ and text, like GitLab's "Collapse sidebar"; user, 07/11/2026: the arrow next to the app icon jumped under it when collapsed). Collapsed, the row keeps its place at the bottom, shows only the icon flipped to |› with the tooltip "Mở rộng". No savings fund in the sidebar (user: duplicate). No search box in the sidebar (user removed it). Collapsed sidebar: icons only; the list is replaced by one theme tile with a calendar icon and a small pulsing dot for the open period (user: period names and ranges are free, so a shortened name such as "10" does not work). `/menu` (2.0) is not used on desktop: its content is the sidebar and 4.0.
  - **Period page 5.0 (fits the window, no page scroll):** one line with the title ▾ (switch period), dates, "Chỉ xem" chip for a past period, tabs Chi tiêu (count) · Thu nhập (count) · Mục tiêu · Thống kê, and ⋯ (Sửa kỳ, Cài đặt cho kỳ này, Xóa kỳ). Below it one slim row of totals (about 44px high): Còn lại (gradient card) · Thu · Chi · Số dư, label left and value right (user: shrink the total cards). Thống kê (5.3) is a tab here, the same route as the phone page. The sheet and the right panel fill the rest and always have the same height (user); free space at the bottom of the goals panel is a dashed "＋ Danh mục" area instead of blank space.
  - **Sheet (5.1 on desktop):** columns Ngày | Mô tả | Số tiền | Danh mục (user: category last; no action column). Order: most recent day on top and, inside a day, the newest entry first (user, like mobile). Day cell merged over the day's rows (user: Excel-like merge), sticky while a long day scrolls: a calendar leaf (month strip "Th<month>", day number in medium weight; today's strip filled with the theme colour), the weekday (muted) and the day total (regular weight, not red) beside it (user rejected the earlier bold version). A 2px theme line separates days (user: the old line was almost invisible). Footer "Tổng" in the Số tiền column, sticky at the bottom (user: align with the amounts); no row/day counts or keyboard hints under the table (user: not helpful). Amounts ≥ the period's highlight value (Tô màu khoản chi lớn từ, 200 in the sample) are red, as on mobile.
  - **Adding (user: like Excel, no pop-up):** a "＋ Thêm khoản chi" row is ALWAYS shown at the top of the sheet (user, 07/11/2026; it was hover-only before); clicking it, the toolbar button "＋ Thêm khoản chi" or the key N opens a new row at the top of today, inside today's merged day. Hovering a day turns its total into "＋ Thêm" (adds at the top of that day). **Insert between entries (user: like inserting a row in an MS Word table):** when the pointer is within 8px of a row border (in the Mô tả / Số tiền / Danh mục cells, not the day column), a 2px theme line appears on that border with a ⊕ at its left end (no day label: user, 07/11/2026); clicking the line or ⊕ opens the new row on that line. The top edge of a row inserts ABOVE that row and the bottom edge BELOW it, always in the day of the row the pointer is in, so at the border between two days the upper half belongs to the upper day and the lower half to the lower day. The top edge of the newest row shows no line (the add row is there). No line while a new row or a cell edit is open, and none in a past period. Mouse-free alternative: right-click a row → Thêm dòng phía trên / Thêm dòng phía dưới. A new row opened at the top has the date field in its day cell (changing it moves the row); a row opened on an insert line takes that day and position (no date field). Category defaults to the last used one. Enter on Mô tả → Số tiền; Enter on Số tiền saves (amount > 0) and opens the next new row in the same place (top of today, or the same insert line). Tab moves between fields; Esc cancels; an empty new row is dropped when focus leaves it. Same save function as sheet 5.4/5.9. **Order inside a day (user, 07/11/2026):** by creation time, newest first, as on the phone; keeping an inserted position is not important for the business. So the insert line only chooses the day: once saved, the entry takes its place by creation time (the top of that day). No new stored field.
  - **Editor look (user: the default controls looked raw):** the new row is tinted with the theme (7%) with a 3px accent bar on its left; each field is a themed rounded box (28px high, light theme border, theme focus ring), not the browser default. Số tiền takes digits only and shows thousands dots while typing (e.g. "1.250"), right aligned. Danh mục is a picker, not a native select: a field with the category tile, name and ▾; Space, ↓, a click or typing a letter opens a themed list under it (opens above when there is no room) with each category's tile and a ✓ on the current one, filtered by what is typed; ↑/↓ move, Enter or Tab chooses, Esc closes it without cancelling the row. The same picker edits an existing row's category. Dates use a themed field ("26/10/2026" with a calendar icon) and a themed month calendar instead of the browser's date picker (user, 07/11/2026): header ‹ Tháng 10/2026 ›, weekdays T2…CN, today ringed in the theme colour, the chosen day filled, days outside the allowed range greyed out, footer "Hôm nay" (and "Không có" for an optional date). Keys: arrows move the day, PageUp/PageDown the month, Enter picks, Esc closes; Enter, Space or ↓ on the field opens it. Allowed range: a new row from the period start to its end (no upper limit for the open period), the same as the phone's DateField; 4.1 Ngày kết thúc from the start date on and optional ("Chưa kết thúc"); a savings row from the period start on. The same field is used in the 4.1 dialog and the 7.0 savings row (whose Gửi vào / Rút ra is a two-way switch instead of a native select).
  - **Editing and deleting:** ONE click on a cell edits it in place (user, 07/11/2026: double-click was one step too many); a click on Danh mục opens the category picker; a click puts the cursor at the end of the text (nothing is selected, so typing adds), while Enter or F2 select the value. Clicking another cell saves the cell being edited first. Esc cancels and leaves the cell selected; arrows move between cells; Enter or F2 edits the selected cell; typing replaces its value; Del deletes with an undo toast (Hoàn tác). Right-click a row: Thêm dòng phía trên, Thêm dòng phía dưới, Sửa mô tả, Sửa số tiền, Đổi danh mục, Xóa dòng. Hovering a row shows a small × at the end of its last cell (user: delete without a dedicated column; the duplicate action was removed). No Ctrl Z (recommendation accepted): the Hoàn tác of the delete toast is enough, so the store needs no undo history.
  - **Goals panel (Chi tiêu tab):** Sinh hoạt (two-tone bar, Còn / Vượt, untracked amount) and the goals with bars. Targets and the Sinh hoạt maximum are edited in place by clicking the dashed amount; a pencil on hover opens 5.6 (user: edit goals right there). Hovering a goal does NOT highlight rows, and hovering a row does not highlight its goal (user: not needed). The toolbar panel button (target icon) collapses the panel so the sheet takes the full width (user). On the Thu nhập tab the panel shows the savings fund. A past period has no editing anywhere.
  - **Thống kê tab:** calendar beside the day graph and the share per category. Legend rule (user): the name column is as wide as the longest name up to 200px, so "Không nguồn gốc" stays on one line and the bars shrink; a longer name wraps and its next line starts where the text starts, not under the icon (same rule for goal names in the panel).
  - **Sheets and dialogs:** every sheet becomes a centered dialog with the same fields (one `Sheet` component with a desktop mode); menus and popovers have no dimmed backdrop. Enter presses the primary button.
  - **Esc (user):** cancels anything being edited: new row, cell edit, filter box, rename, inline amounts, savings row, settings values, dialogs and menus.
  - **4.0 on desktop (with 2.0):** "Xin chào, <name>" (rename in place), Tạo kỳ mới, then all periods as table rows grouped by year (Kỳ, Thời gian, Thu, Chi, Khoản). No summary cards on top (user: savings data and the active period are shown elsewhere, avoid duplicates; the active-period card is removed too, confirmed). Hover a row: Mở, Sửa (4.1 as a dialog with the phone's fields: Tên kỳ, Ngày bắt đầu, Còn lại từ tháng trước as a value; corrected 07/11/2026, the mockup had invented an end date and a carry-over choice), Đóng kỳ, Xóa. A year header collapses its rows in place without re-rendering the page (user).
  - **7.0:** total wealth, period card and fund side by side; transfers as a table (Ngày, Kỳ, Loại, Số tiền), newest first, Số dư ban đầu last and edited in place (7.1). No adding here: as on the phone, money moves only inside a period (Thu nhập tab); clicking a transfer opens its period on Thu nhập. (Corrected 07/11/2026: the mockup had an add row and a running-balance column that the app does not have.)
  - **6.0 + 6.4:** same groups and rule as the phone (P23): Cài đặt cho kỳ hiện tại only when opened from the period's ⋯ → Cài đặt cho kỳ này, read-only for a past period; from the sidebar only Cài đặt chung. Left list jumping to the groups; values edited in place (no sheet 6.1); theme grid in the page with the app's 7 themes (`components/themes.ts`), a click recolours at once; Nhập dữ liệu also accepts a dropped file. **8.0 + 8.1:** split screen, one page with a Đăng nhập / Tạo tài khoản switch.
  - **Look and feel (user):** theme-tinted background with the faint "+" pattern, as on mobile; scrollbars drawn in the theme colour (thin, rounded, transparent track); only editable text can be selected (inputs, the cell in edit); native tooltips only where the label is not visible (icon-only buttons, collapsed sidebar), never repeating visible text; no keyboard-shortcut hints on items. Animations: pages fade in, tab content slides in the tab's direction with a sliding underline, list rows slide in one after another, new rows slide in, dialogs pop, buttons and cards lift slightly on hover.
  - **Left out of the first version (recommendation accepted):** no Ctrl K quick-search palette, no `?` shortcut list, no G-then-P/T/C page keys: they had no visible entry and would be hard to discover. The keys that stay: N (new row), / (filter box), arrows / Enter / F2 / Del / Esc in the sheet, Enter / Esc in fields, pickers and dialogs.
  - **Defaults for what is not drawn (recommendation accepted):** toasts, the update notice and the error screens are the phone ones, centred in the content area. An empty period shows "Chưa có khoản nào" and a Thêm khoản chi button in the sheet. Savings moves (5.10) are rows on the Thu nhập tab (Loại Gửi tiết kiệm / Rút tiết kiệm, same rules as 5.10: a withdrawal above the fund is refused with a toast, as on 7.0). Thống kê is available for a past period too (the `#d5-1g` frame greys the tab only because the sample has no Tháng 9 statistics). Sheets not drawn as desktop frames (4.2, 4.3, 5.7, 5.9, 5.10, 6.2, 7.1, 8.2, 8.3, sign-out) are the generic centred dialog with the phone fields.

Wireframe corrections (the wireframe was wrong, the UI already behaves like this; not UI work): 2.1 now draws its sheet (title, ✕, input, Lưu) over the dimmed 2.0 with its tiles; 4.0 shows no header for a year without periods (the stray 2025 is gone); the plain category "Giải trí" (nothing spent) was added to the sample data so 5.2 can show plain categories; in the UI an expense that has a category but no description shows the category's name on 5.1 (the frames always have a description).

The earlier design changes (P7–P15: day totals, Material icons, theme tokens, summary card, pill slider, floating bar, goals blocks/list, theme picker 6.4, update notice; 1.0 / 1.1 removed, 3.0 merged into 7.0, the two-tab bar with 5.3 as its own page and Cài đặt in the ⋯ menu, the "Đặt làm mục tiêu" switch on 5.6, the narrower Hủy on two-button dialogs; P16–P22: 5.1 rows with category badges and day boxes, no untracked tile on 5.4/5.5 and "Không nguồn gốc", 5.2 untracked category and two-tone Sinh hoạt bar, 5.3 calendar / line graph / category chart with untracked, months paging, sticky swipe between the 5.0 tabs and the 5.3 charts) are built in the UI. When a new design change is made on the wireframe first, list it here, one line each, and delete the line when the UI implements it; a sync must not undo these.
