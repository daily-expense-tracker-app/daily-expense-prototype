# Screen registry

The index of all screens, kept in step with the 2.0 web app (`daily-expense-ui/docs/screens.md` is the source). **The picture is at `wireframes.html#<anchor>`.** The per-screen files in `specs/` are from the 1.0 design and are not updated for 2.0 (see "Specs" below).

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
| 5.4. | Add / Edit Expense | Thêm / Sửa khoản chi | Sheet | `#s5-4` |
| 5.5. | Add Untracked Expense | Thêm khoản chi (Không DM) | Variant of 5.4 | `#s5-5` |
| 5.6. | Add / Edit Category | Thêm / Sửa danh mục (switch Đặt làm mục tiêu) | Sheet | `#s5-6`, `#s5-6b`, `#s5-6c`, `#s5-6d` |
| 5.7. | Delete Category | Xóa danh mục “…”? | Dialog | `#s5-7` |
| 5.9. | Add / Edit Income | Thêm / Sửa thu nhập | Sheet | `#s5-9` |
| 5.10. | Savings Transfer | Tiết kiệm (Gửi vào / Rút ra) | Sheet | `#s5-10`, `#s5-10b` |
| **6.0.** | Settings | Cài đặt | Page | `#s6-0` |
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


## Retired numbers
- **1.0. Welcome**: removed in 2.0 (a new account goes from 8.1 straight to 2.0; the first period is created automatically).
- **1.1. Your Name**: removed in 2.0 (the name defaults to "Bạn", changed on 2.0 via the pencil).
- **3.0. Overview**: merged into 7.0. Savings in 2.0 (the total wealth, bar and active-period card moved to the top of 7.0).
- **5.8. Living Expense**: merged into 5.3. Statistics (D43).
- Before D43, 5.1 was "Spending" and 5.3 was "Income". Both are now part of 5.1. Logging, and 5.3 was reassigned to Statistics in that one-time renumbering.

## Baseline and planned changes (wireframe ahead of the UI)
**UI baseline:** commit `73e285c` of `daily-expense-ui` (07/11/2026) plus the uncommitted `S6_1_SettingSheet.tsx`. See what the UI changed since: `git log --oneline 73e285c..HEAD -- src docs/screens.md` in the UI repo. The `sync-wireframe` skill updates this line and the header of `wireframes.html`.

Planned changes, one line each:
- **5.3 charts** (`#s5-3`, `#s5-3c`, `#s5-3b`): the "Danh mục & không danh mục" chart is removed; the page has two charts. Chart 1 "Chi tiêu theo ngày": a month calendar (weeks T2–CN, each day with its total; a day whose total reaches the 6.0 setting "Tô màu khoản chi lớn từ" (`settings.largeFrom`, 200 by default: the same value that turns a large expense red on 5.1) is red; days without entries empty), under it a line graph (straight segments, no points, scaled to the busiest day, ending at the last logged day) and a "Chỉ tính sinh hoạt" switch (off by default) that limits both to Sinh hoạt spending (categorized + untracked). Chart 2 "Mục tiêu": a wider ring on a white disc; the legend is one column (category badge with its icon, name left, amount right), with "Không nguồn gốc" (untracked spending, grey) as its own part last, under a dividing line, so Sinh hoạt shows only what was categorized. → ui-change-plan.md#P19, ui-change-plan.md#P20
- **5.1 rows and day boxes** (`#s5-1`, `#s5-0m`, 6.4 preview): an expense row is a faint tone of the theme (no longer tinted with the goal colour) with a small rounded badge in the goal's colour and icon before the name (a grey "?" badge when untracked); the goal-name chip on the right is removed. The day box is a white card with a theme-coloured border and a soft shadow (it was a barely visible grey). → ui-change-plan.md#P16
- **5.4 / 5.5 no untracked tile** (`#s5-4`, `#s5-5`, `#s5-2`, `#s5-2b`): the "Không" / "Không DM" tile is removed. The add-expense sheet opens with **no category selected**; saving that way records the item as untracked ("Không nguồn gốc") until the user assigns a category later (tapping the selected tile again clears it). Untracked still counts toward Sinh hoạt. The Mô tả field is always shown (so the sheet does not jump), but greyed out and not editable while no category is chosen; choosing a category enables it, clearing the category greys it out again (user decision). On 5.2 the Sinh hoạt progress bar has two tones: solid theme colour for categorized spending, a lighter tone of the theme for untracked spending (replaces the single solid bar). Untracked spending is listed on 5.2 (`#s5-2`, `#s5-2b`, `#s5-2c`) as a category of its own, last, after the plain categories and their thin line: grey "?" badge, name "Không nguồn gốc", only the amount spent (no target, bar or ring), in the chosen blocks or list view (in blocks, the icon is the same 40px circle as a goal's ring, filled with the category's tint and without a progress ring, not a larger rounded square); it is not part of the goal totals, not openable (nothing to edit) and hidden when the untracked amount is 0 (user decisions). The new-category tile is only a ＋ icon, no text, and names under the tiles are centered. The grey filled "?" badge (no dashed border) stays for untracked rows on 5.1 and the 5.3 legend. → ui-change-plan.md#P17, ui-change-plan.md#P18
- **Untracked spending label** (5.1, 6.4 preview, 5.3): "Không nguồn gốc" instead of "Không danh mục". → ui-change-plan.md#P17
- **5.3 calendar over several months** (`#s5-3d`, `#s5-3e`, `#s5-3v`): the calendar shows one month of the period at a time and swipes up/down between them (sticky like the sideways swipe); days outside the period are greyed out and empty, even if another period has entries on them. The line graph covers the whole period and scrolls horizontally, months on alternating backgrounds with their name on top. Mechanics: the calendar covers only the current period; a day outside it is greyed out with no amount even if another period logged on it. The vertical swipe sticks to the finger and settles on the nearer month (or the other one after a quick flick); a period inside one month has nothing to swipe to. The graph opens on the latest logged day, keeps its own horizontal scroll (a sideways drag on it scrolls the graph, it does not switch the chart), months alternate two background tones and each name is centered on the part of its month in view; the y scale is the busiest day of the whole period. The red-day rule (confirmed by the user): the day's total is highlighted when it reaches (≥) the "Tô màu khoản chi lớn từ" setting; it applies the same in the Chỉ tính sinh hoạt view. For a period without an end date, the months from its start month up to today's month are offered, no future month (user decision). → ui-change-plan.md#P21
- **5.3 swipe between charts** (`#s5-3s`): the whole page can be swiped left/right between the two charts, following the finger like 5.0 (half of each visible mid-swipe); the header stays fixed. → ui-change-plan.md#P22
- **5.0 swipe between tabs** (`#s5-1s`): swipe left/right switches Ghi chép and Mục tiêu, the page following the finger (half of each tab visible mid-swipe); header, summary card and bottom bar stay fixed. → ui-change-plan.md#P22

Wireframe corrections (the wireframe was wrong, the UI already behaves like this; not UI work): 2.1 now draws its sheet (title, ✕, input, Lưu) over the dimmed 2.0 with its tiles; 4.0 shows no header for a year without periods (the stray 2025 is gone); the plain category "Giải trí" (nothing spent) was added to the sample data so 5.2 can show plain categories.

The earlier design changes (P7–P15: day totals, Material icons, theme tokens, summary card, pill slider, floating bar, goals blocks/list, theme picker 6.4, update notice; 1.0 / 1.1 removed, 3.0 merged into 7.0, the two-tab bar with 5.3 as its own page and Cài đặt in the ⋯ menu, the "Đặt làm mục tiêu" switch on 5.6, the narrower Hủy on two-button dialogs) are built in the UI. When a new design change is made on the wireframe first, list it here, one line each, and delete the line when the UI implements it; a sync must not undo these.
