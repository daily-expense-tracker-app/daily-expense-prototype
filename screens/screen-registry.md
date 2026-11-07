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


## Retired numbers
- **1.0. Welcome**: removed in 2.0 (a new account goes from 8.1 straight to 2.0; the first period is created automatically).
- **1.1. Your Name**: removed in 2.0 (the name defaults to "Bạn", changed on 2.0 via the pencil).
- **3.0. Overview**: merged into 7.0. Savings in 2.0 (the total wealth, bar and active-period card moved to the top of 7.0).
- **5.8. Living Expense**: merged into 5.3. Statistics (D43).
- Before D43, 5.1 was "Spending" and 5.3 was "Income". Both are now part of 5.1. Logging, and 5.3 was reassigned to Statistics in that one-time renumbering.

## Baseline and planned changes (wireframe ahead of the UI)
**UI baseline:** commit `3fa6f8d` of `daily-expense-ui` (07/11/2026) plus the uncommitted `S6_1_SettingSheet.tsx`, `SwipePager.tsx`, `S5_3_Statistics.tsx` and `components.css`. See what the UI changed since: `git log --oneline 3fa6f8d..HEAD -- src docs/screens.md` in the UI repo. The `sync-wireframe` skill updates this line and the header of `wireframes.html`.

Planned changes, one line each:
- **6.0 settings in two groups** (`#s6-0`, `#s6-0p`, `#s6-0q`; ghosts in `#s6-1`..`#s6-3`): the page is split into two boxes styled like a day box on 5.1 (white card, theme border), each under a bold group title. **Cài đặt cho kỳ hiện tại** (top): a first line with the period's name and dates (e.g. "Tháng 10/2026 · 01/10/2026 → chưa kết thúc"), then "Mức sinh hoạt tối đa mong đợi" and "Tô màu khoản chi lớn từ", both stored ON THE PERIOD (each → 6.1). **Cài đặt chung** (below): Giao diện, Tài khoản, Dữ liệu, unchanged, as small section labels inside one box. Mechanics (user decisions): the top group exists only when 6.0 is opened from 5.0 ⋯ → Cài đặt, for the period shown on 5.0 (a past period's ⋯ menu has Cài đặt too); opened from the menu (2.0 ⚙) there is no period, so the group is absent and only Cài đặt chung shows. For a past (closed) period the group shows that period's own values greyed out (45% opacity), no ›, not tappable; only the open period is editable. "Tô màu khoản chi lớn từ" becomes a per-period value (it was one app-wide `settings.largeFrom`): 5.1 red amounts and the 5.3 red days of a period use that period's value; a new period starts with the previous one's value, like the living max; stored-data change with a migration that copies today's value into every existing period (the app-wide settings value is dropped). The 6.1 sheet edits the open period's value; editing never touches other periods. No currency or unit is assumed, so there is no default amount (user decision): a new account's first period starts with Mức sinh hoạt tối đa mong đợi = 0 and Tô màu khoản chi lớn từ = blank (null = never highlight); later periods still copy the previous period's values; the migration keeps every existing user's values as they are, and the app-wide `settings.livingMax` and `settings.largeFrom` are removed. Display and editing: on 6.0 an unset value shows "—" (0 for the living max counts as unset); on 6.1 the amount box may be left empty and Lưu stays enabled (empty living max saves as 0, empty highlight saves as blank); blank highlight means no amount on 5.1 is red and no day on the 5.3 calendar is red. ASSUMPTIONS of mine, not yet confirmed by the user, for a living max of 0 (not set): the Sinh hoạt card on 5.2 shows only the spent amount (no "/ 0"), is never red, and its two-tone bar splits the full width between categorized and untracked spending; 5.2 totals, 5.3 charts and the "Còn lại" arithmetic on 5.0 are unchanged (they use spending, not the maximum). Chosen by the user: the period-name line is shown (option "Add the period name line"). Caption of 6.1 updated: the living max no longer "applies to new ones" as a global default; a new period copies the previous period's living max and highlight value. → ui-change-plan.md#P23

Wireframe corrections (the wireframe was wrong, the UI already behaves like this; not UI work): 2.1 now draws its sheet (title, ✕, input, Lưu) over the dimmed 2.0 with its tiles; 4.0 shows no header for a year without periods (the stray 2025 is gone); the plain category "Giải trí" (nothing spent) was added to the sample data so 5.2 can show plain categories; in the UI an expense that has a category but no description shows the category's name on 5.1 (the frames always have a description).

The earlier design changes (P7–P15: day totals, Material icons, theme tokens, summary card, pill slider, floating bar, goals blocks/list, theme picker 6.4, update notice; 1.0 / 1.1 removed, 3.0 merged into 7.0, the two-tab bar with 5.3 as its own page and Cài đặt in the ⋯ menu, the "Đặt làm mục tiêu" switch on 5.6, the narrower Hủy on two-button dialogs; P16–P22: 5.1 rows with category badges and day boxes, no untracked tile on 5.4/5.5 and "Không nguồn gốc", 5.2 untracked category and two-tone Sinh hoạt bar, 5.3 calendar / line graph / category chart with untracked, months paging, sticky swipe between the 5.0 tabs and the 5.3 charts) are built in the UI. When a new design change is made on the wireframe first, list it here, one line each, and delete the line when the UI implements it; a sync must not undo these.
