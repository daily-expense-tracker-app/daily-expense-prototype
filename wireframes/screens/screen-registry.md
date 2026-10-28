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
| 5.2. | Goals | tab Mục tiêu | Tab | `#s5-2` |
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
| **7.0.** | Savings | Tiết kiệm | Page | `#s7-0`, `#s7-0b` |
| 7.1. | Base Savings | Số dư ban đầu | Sheet | `#s7-1` |
| **8.0.** | Sign In | Đăng nhập | Page | `#s8-0`, `#s8-0b` |
| 8.1. | Sign Up | Tạo tài khoản | Page | `#s8-1` |
| 8.2. | Change Password | Đổi mật khẩu / Đặt mật khẩu mới | Sheet; page when forced | `#s8-2`, `#s8-2b` |
| 8.3. | Email | Email | Sheet | `#s8-3` |

Not numbered (drawn at the end of `wireframes.html`): the toast (`#toast`), the sign-out dialog (`#s6-3`) and the error screens (`#err-boot`, `#err-crash`).

The navigation tree is in `../ux/information-architecture.md` (1.0 layout: the app now opens on 5.0 and 2.0 sits behind ☰).

## Retired numbers
- **1.0. Welcome**: removed in 2.0 (a new account goes from 8.1 straight to 2.0; the first period is created automatically).
- **1.1. Your Name**: removed in 2.0 (the name defaults to "Bạn", changed on 2.0 via the pencil).
- **3.0. Overview**: merged into 7.0. Savings in 2.0 (the total wealth, bar and active-period card moved to the top of 7.0).
- **5.8. Living Expense**: merged into 5.3. Statistics (D43).
- Before D43, 5.1 was "Spending" and 5.3 was "Income". Both are now part of 5.1. Logging, and 5.3 was reassigned to Statistics in that one-time renumbering.

## Baseline and planned changes (wireframe ahead of the UI)
**UI baseline:** commit `bc7ceea` of `daily-expense-ui` (29/10/2026). See what the UI changed since: `git log --oneline bc7ceea..HEAD -- src docs/screens.md` in the UI repo. The `sync-wireframe` skill updates this line and the header of `wireframes.html`.

Designed on the wireframe first, not in the UI yet. The detailed plan is `../ui-change-plan.md` (items P1–P6). Delete a line when the UI implements it; a sync must not undo these:
- **1.0 Welcome and 1.1 Your Name removed:** a new account goes 8.1 → 2.0 with the name "Bạn" and the first period created automatically. → `../ui-change-plan.md` P1
- **3.0 Overview merged into 7.0 Savings:** total wealth, bar and the active period card on top, then the fund and transfers. Home loses the Tổng quan card. → P2
- **5.0 bottom bar:** only Ghi chép · ＋ (curved notch) · Mục tiêu. The Thống kê tab becomes 5.3 as a page opened from a "Thống kê ›" pill on the summary card; Cài đặt goes into the ⋯ menu; the Tiết kiệm tab is gone (7.0 opens from Home). Past periods: two tabs, no ＋, no notch. → P3, P4
- **5.6 Add / Edit Category:** the switch "Đặt làm mục tiêu" (off for a new category; a plain category has no planned amount, is not on 5.2, but is on 5.4 and in the 5.3 charts). 5.4 "＋ Danh mục mới", 5.7 "Xóa danh mục". → P5
- **Two-button dialogs (4.2, 4.3, 5.7, 6.2, sign-out):** Hủy narrower, labels on one line, centred. → P6

## Specs
`specs/*.md` describe the 1.0 screens. Where a spec and `wireframes.html` differ, the wireframe (and the app) win. 2.1, 4.2, 4.3, 5.9 (not drawn before), 6.1, 6.2 and 8.x have no spec.
