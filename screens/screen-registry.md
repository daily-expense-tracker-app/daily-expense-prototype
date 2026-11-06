# Screen registry

The index of all screens, kept in step with the 2.0 web app (`daily-expense-ui/docs/screens.md` is the source). **The picture is at `wireframes.html#<anchor>`.** The per-screen files in `specs/` are from the 1.0 design and are not updated for 2.0 (see "Specs" below).

## Naming convention (D28)
`<number>.<sub_number>. <Name>`: the number is a main page and `.0` is the page itself. Sub-numbers are its tabs, sub-pages, sheets and dialogs, with tabs first. Numbers are stable, and retired numbers are never reused.

## Screens

| # | Name | Vietnamese | Type | Anchor |
|---|---|---|---|---|
| **2.0.** | Home (menu, `#/menu`) | Xin chào, (name) 👋 | Page | `#s2-0` |
| 2.1. | Edit Name | Đổi tên | Sheet | `#s2-1` |
| **4.0.** | Periods | Ghi chép | Page | `#s4-0` |
| 4.1. | Create / Edit Period | Tạo kỳ mới / Sửa kỳ | Sheet | `#s4-1`, `#s4-1b` |
| 4.2. | Delete Period | Xóa kỳ “…”? | Dialog | `#s4-2` |
| 4.3. | Close Period | Đóng kỳ “…”? | Dialog | `#s4-3` |
| **5.0.** | Period Detail (the first page) | (period name) | Page, bottom bar (Ghi chép · ＋ · Mục tiêu) | `#s5-0m`, `#s5-0p` |
| 5.1. | Logging | tab Ghi chép | Tab | `#s5-1`, `#s5-1b` |
| 5.2. | Goals | tab Mục tiêu | Tab | `#s5-2`, `#s5-2b` |
| 5.3. | Statistics | Thống kê | Page (opened from the 5.0 summary card) | `#s5-3`, `#s5-3b` |
| 5.4. | Add / Edit Expense | Thêm / Sửa khoản chi | Sheet | `#s5-4` |
| 5.5. | Add Untracked Expense | Thêm khoản chi (Không DM) | Variant of 5.4 | `#s5-5` |
| 5.6. | Add / Edit Category | Thêm / Sửa danh mục (switch Đặt làm mục tiêu) | Sheet | `#s5-6`, `#s5-6b`, `#s5-6c`, `#s5-6d` |
| 5.7. | Delete Category | Xóa danh mục “…”? | Dialog | `#s5-7` |
| 5.9. | Add / Edit Income | Thêm / Sửa thu nhập | Sheet | `#s5-9` |
| 5.10. | Savings Transfer | Tiết kiệm (Gửi vào / Rút ra) | Sheet | `#s5-10`, `#s5-10b` |
| **6.0.** | Settings | Cài đặt | Page | `#s6-0` |
| 6.1. | Edit Setting | (setting name) | Sheet | `#s6-1` |
| 6.2. | Import Data | Nhập dữ liệu ngày …? | Dialog | `#s6-2` |
| 6.4. | Theme (planned) | Chủ đề | Page | `#s6-4`, `#s6-4b` |
| **7.0.** | Savings | Tiết kiệm | Page | `#s7-0`, `#s7-0b` |
| 7.1. | Base Savings | Số dư ban đầu | Sheet | `#s7-1` |
| **8.0.** | Sign In | Đăng nhập | Page | `#s8-0`, `#s8-0b` |
| 8.1. | Sign Up | Tạo tài khoản | Page | `#s8-1` |
| 8.2. | Change Password | Đổi mật khẩu / Đặt mật khẩu mới | Sheet; page when forced | `#s8-2`, `#s8-2b` |
| 8.3. | Email | Email | Sheet | `#s8-3` |

Not numbered (drawn at the end of `wireframes.html`): the toast (`#toast`), the update notice (`#upd`, planned), the sign-out dialog (`#s6-3`) and the error screens (`#err-boot`, `#err-crash`).


## Retired numbers
- **1.0. Welcome**: removed in 2.0 (a new account goes from 8.1 straight to 2.0; the first period is created automatically).
- **1.1. Your Name**: removed in 2.0 (the name defaults to "Bạn", changed on 2.0 via the pencil).
- **3.0. Overview**: merged into 7.0. Savings in 2.0 (the total wealth, bar and active-period card moved to the top of 7.0).
- **5.8. Living Expense**: merged into 5.3. Statistics (D43).
- Before D43, 5.1 was "Spending" and 5.3 was "Income". Both are now part of 5.1. Logging, and 5.3 was reassigned to Statistics in that one-time renumbering.

## Baseline and planned changes (wireframe ahead of the UI)
**UI baseline:** commit `1449882` of `daily-expense-ui` (06/11/2026). See what the UI changed since: `git log --oneline 1449882..HEAD -- src docs/screens.md` in the UI repo. The `sync-wireframe` skill updates this line and the header of `wireframes.html`.

Planned changes, one line each:
- **P7** day-total pill in each day header of 5.1 (`.dsum`) → ui-change-plan.md#P7
- **P8** Material Symbols Rounded replace every emoji and text glyph used as an icon, the category icons included (the 16 choices of the 5.6 picker) → ui-change-plan.md#P8
- **P9** theme tokens (`--t-*`, defaults = Xanh ngọc) behind the summary card, ＋, bottom bar, slider, day totals and main buttons; no visible change on its own → ui-change-plan.md#P9
- **P10** summary card: Còn lại and the Thống kê › pill on top, the big number and Số dư below, Thu / Chi on the right with in/out arrows → ui-change-plan.md#P10
- **P11** Chi tiêu / Thu nhập slider (and Gửi vào / Rút ra on 5.10) as a pill track with count badges → ui-change-plan.md#P11
- **P12** floating bottom bar (`.dock`) in the theme's light tone, white pill for the active tab, raised ＋; past periods two tabs only → ui-change-plan.md#P12
- **P13** 5.2 grid / list toggle on the Đã chi line; blocks with a status ring are the default (`#s5-2`), the list is today's rows (`#s5-2b`) → ui-change-plan.md#P13
- **P14** theme picker: Giao diện / Chủ đề on 6.0 (dot in the current theme's colors) → new page 6.4 Chủ đề (preview, swipeable row of 7 themes, Áp dụng); the theme is saved with the account; 6.3 is skipped because `#s6-3` is the sign-out dialog → ui-change-plan.md#P14
- **P15** update notice (`#upd`): once per new version, "Đã cập nhật phiên bản mới" with the version in a badge and OK → ui-change-plan.md#P15

The earlier design changes (1.0 / 1.1 removed, 3.0 merged into 7.0, the two-tab bar with 5.3 as its own page and Cài đặt in the ⋯ menu, the "Đặt làm mục tiêu" switch on 5.6, the narrower Hủy on two-button dialogs) are built in the UI. When a new design change is made on the wireframe first, list it here, one line each, and delete the line when the UI implements it; a sync must not undo these.
