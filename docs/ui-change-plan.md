# UI change plan

Based on: UI commit `bb1bd00` (daily-expense-ui) · wireframe commit: the one recorded in `daily-expense-ui/docs/wireframe-sync.md` (daily-expense-prototype) · 2026-11-07
How to use: implement the items in the suggested order; each is independent unless it names a dependency. When an item is done, tell the user, so the next run of the skill marks it implemented and removes it from the wireframe's planned list.
Sizes: phone frames (`wireframes.html`) are the app scaled by 0.77 (`wireframe px / 0.77`). The desktop page `wireframes-desktop.html` is drawn at the app's real size (1440 × 900), so its CSS values are app px as they are; `wireframes.html` only shows it scaled. Colors, ratios and texts are exact.
Theme tokens: the desktop mockup uses its own variable names; in the app use the theme tokens of `src/styles/tokens.css`: mockup `--acc` → `--t-acc`, `--acc-l` → `--t-acc-l`, the `--g1`/`--g2` gradient → `--t-card`, `--ink` → `--text`, `--mute` → `--muted`, `--line` → `--border`, `--exp` → `--expense`, `--inc` → `--income`. The mockup's six theme swatches are illustrative: use the app's themes (`components/themes.ts`).
Rules behind every desktop item: `docs/screen-registry.md` → "Desktop layout (≥ 1024px, mouse)" (the user's decisions with reasons). Read it with the item.

## Order and dependencies
P24–P30 are built (see Implemented). P31 is what is left of the desktop design; its parts are independent of each other.
State for the next session: the UI is ahead of the wireframe baseline (`bb1bd00`); run `plan-ui-changes` (it syncs the wireframe first) before planning anything new. The phone layout must not change: every desktop rule lives behind `useLayout() === 'desktop'` (`src/layout/useLayout.ts`) or in `src/styles/desktop.css` under `html.desk`.

## P31. Desktop: parts built simpler than the wireframe · status: todo
Built in P25–P30 but simpler than the frames; each bullet can ship on its own. Rules: `docs/screen-registry.md` → "Desktop layout".
- **8.0 / 8.1** (`#d8-0`): 8.0 is a split screen (`S8_0_SignIn.tsx`, `.desk .welcome` in `desktop.css`) but 8.1 keeps its own page and there is no Đăng nhập / Tạo tài khoản switch on the form. Add the two-way switch (navigates `/` ↔ `/signup`) and give 8.1 the same split screen. The 8.0 split screen was not checked visually (it needs signing out).
- **7.0** (`#d7-0`): today the phone cards in a centred 760px column. Build the transfers table (Ngày, Kỳ, Loại, Số tiền; newest first; row click opens the period on Thu nhập) and edit Số dư ban đầu in place (7.1 rules; `InlineAmount` in `S5_0_PeriodDetail/desktop/` can be reused).
- **6.0 + 6.4** (`#d6-0`): today the phone page centred. Add the left jump list (Kỳ hiện tại, Giao diện, Tài khoản, Dữ liệu), edit the two period values in place instead of the 6.1 dialog (an empty highlight value saves null), and show the theme grid inside 6.0 instead of the 6.4 page; Email in place (same request as 8.3); drop a .json file on Nhập dữ liệu.
- **Mục tiêu tab** (`#d5-2`): cards have hover ✓ / pencil / delete and an add card (`S5_2_Goals.tsx`); the target on a card is not yet edited in place (only in the goals panel beside the sheet).
- **Thống kê tab** (`#d5-3`): both charts side by side; the day graph has no hover crosshair yet (value tooltip and the matching calendar day outlined). The second chart is the app's ring with its legend (the frame drew bars with %); the legend follows the wrap rule. Decide whether the ring stays.
- **e2e**: `e2e/desktop.spec.ts` was written but not run: on 07/11/2026 the local stack answered every sign-up with "Có lỗi, thử lại sau", and the existing phone spec `accounts.spec.ts` failed the same way (environment, not the desktop code). Fix the stack, then run `npx playwright test`.
- **Decisions made while building, for the user to confirm:** 4.0 has no "Đóng kỳ" row action (the app closes a period only by creating the next one, 4.3); on the Thu nhập sheet the Loại of an existing row cannot change (income and savings moves are different entries), savings rows have no description; picking "Không nguồn gốc" in a new row clears and greys the description (R3.1); incomes accept a minus sign (D60).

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
