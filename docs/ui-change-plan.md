# UI change plan

Based on: UI commit `97d1f73` (daily-expense-ui) · wireframe commit `e863f73` (daily-expense-prototype) · 2026-11-12
How to use: implement the items in the suggested order; each is independent unless it names a dependency. When an item is done, tell the user, so the next run of the skill marks it implemented and removes it from the wireframe's planned list.
**Wireframe structure (changed 12/11/2026):** the wireframe is no longer one page. `wireframes.html` is an entry page with a menu; the frames are in `wireframes/<page>.html` (start, period, goals, stats, savings, periods, settings, system), each page with its phone frames first and its desktop frames after. Frame anchors are unchanged; refer to a frame as `wireframes/<page>.html#<anchor>` (e.g. `wireframes/savings.html#s7-4`). Old links `wireframes.html#<anchor>` still forward to the right page. References already in the UI repo stay as they are.
Sizes: phone frames are the app scaled by 0.77 (`wireframe px / 0.77`); the values below are already app px. The desktop page `wireframes-desktop.html` is drawn at the app's real size (1440 × 900), so its CSS values are app px as they are.
Theme tokens: the desktop mockup uses its own variable names; in the app use the theme tokens of `src/styles/tokens.css`: mockup `--acc` → `--t-acc`, `--acc-l` → `--t-acc-l`, `--acc-d` → `--t-acc`, `--ink` → `--text`, `--mute` → `--muted`, `--line` → `--border`, `--exp` → `--expense`, `--inc` → `--income`, `--amber` → `#EAB308` / the app's amber.
Rules behind every item: `docs/screen-registry.md` → "Baseline and planned changes" (the user's decisions with reasons). Read the entry an item names.

## Order and dependencies
1. P48 (deposit limit), P49 (desktop category filter) and P50 (desktop totals row) are small and independent: any time.
2. P43 (wallet data) first for the savings work; then P44 (phone 7.x screens and dialogs) and P46 (5.10 and Thu nhập), in either order; P45 (desktop 7.0) after P44 (it reuses its dialogs); P47 (wallet goals) last, after P44 and P45.
3. **Backend for the wallets (user note: plan it if needed):** none expected. The service stores one encrypted vault per user and never reads the data (`daily-expense-service/README.md`; no reference to `schemaVersion`, `transfers` or `baseSavings` in its code). Before P43 ships, confirm (a) the vault body size limit still has room (a wallet list adds a few hundred bytes), (b) nothing on the server validates the vault's shape, (c) an older app that downloads v6 data refuses it cleanly (the UI's "newer data" boot error). If any of these fails, plan a service change then.

## P43. Savings wallets: stored data (schema v6) and domain · status: todo
- **Wireframe:** `wireframes/savings.html` (all frames); registry "Savings wallets" and "Savings goal per wallet".
- **Behavior:** savings are held in wallets. Every account has the default wallet **Quỹ chung** (fixed name and colour amber, cannot be edited or deleted, always first). The user can add wallets (name, colour, optional goal). Each transfer (Gửi vào / Rút ra) belongs to one wallet. The one Số dư ban đầu belongs to Quỹ chung. Wallet balance = (Quỹ chung only: Số dư ban đầu) + its deposits − its withdrawals. Tiết kiệm (all savings) = Σ wallet balances = the old fund balance. Tổng tài sản = Tiết kiệm + Số dư of the active period (unchanged formula).
- **Changes:**
  1. `src/data/schema/v6.ts` (new, frozen once released): v5 plus `wallets: Wallet[]` at the data root and `walletId: string` on every `Transfer`. `interface Wallet { id: string; name: string; color: ColorKey; goal: number | null; createdAt: number }` (`goal`: thousands of đồng, null = no goal; used by P47, store it now). Quỹ chung is **not** in the list: it is the fixed id `'main'` (export `MAIN_WALLET = 'main'`); its name comes from i18n, its colour is `amber`.
  2. `src/data/migrations/v5_to_v6.ts`: `wallets: []`, every transfer gets `walletId: 'main'`; nothing else changes (balances stay the same). Register it in `migrations/index.ts`; `schema/current.ts` and `schema/zod.ts` point to v6 (validate `walletId` as a string, `wallets` items, `goal` null or integer > 0).
  3. `src/domain/savings.ts`: `walletBalance(d, walletId, excludeTransferId?)`, `walletIn(d, id)`, `walletOut(d, id)`, `walletsOf(d)` (Quỹ chung first, then by `createdAt`), `walletHistory(d, id)` (as `transferHistory`, filtered). A transfer whose `walletId` is unknown (wallet deleted in another tab) counts as Quỹ chung. Keep `fundBalance` (= Σ wallets) for the totals. `saveTransfer` takes `walletId` in `TransferInput`.
  4. Store recipes in `src/domain/savings.ts`: `saveWallet(d, {name, color, goal}, id?)` (new ones get `newId()`, `createdAt`), `removeWallet(d, id)`: every transfer of that wallet gets `walletId: 'main'`, then the wallet is removed (the total never changes). Quỹ chung can't be saved or removed.
  5. R6.4 per wallet: `transferAllowed` checks the chosen wallet's balance (without the edited entry), not the whole fund; deleting a deposit or moving a transfer to another wallet must not push its wallet below 0 (same "not lower than now" rule as today).
  6. Fixtures and tests, per the UI repo's data rules (`CLAUDE.md`, data format): `src/data/__fixtures__/v6-sample.json`, migration test v5 → v6, domain tests for balances, history, remove (money moves to Quỹ chung), limits.
- **Remove:** nothing yet (the screens change in P44–P46).
- **Tests and docs:** as above; `../daily-expense-app/PLAN.md` data section if it lists the stored shape; `docs/logic-rules` in the wireframe repo already has R6 (to be updated by the wireframe side); CHANGELOG (stored data version 6: older apps can't open data saved by this version).

## P44. 7.0 Savings (phone): total and wallet list; 7.4 wallet history; 7.1 / 7.2 / 7.3 dialogs · status: todo · needs P43
- **Wireframe:** `wireframes/savings.html#s7-0`, `#s7-0b`, `#s7-4`, `#s7-4b`, `#s7-1`, `#s7-2`, `#s7-3`; registry "Savings wallets".
- **Behavior:**
  - 7.0: the Tổng tài sản card as today (bar and legend Tiết kiệm / Hiện có). **The "Kỳ đang theo dõi" card is removed. The transfer list is removed.** Then the label "Ví tiết kiệm" and a white list card: one row per wallet (Quỹ chung first, then by creation): icon tile in the wallet colour (pig icon), name, balance, ›; a tap opens 7.4. Last row "＋ Ví mới" (theme colour) opens 7.2 empty. Quỹ chung's row is highlighted: background `linear-gradient(90deg, #FEF3C7, #FFFBEB 70%)`, a 3px `#F59E0B` edge on the left (inset shadow), name 800, balance 19.5px, a 2px `#F59E0B66` ring around its icon. While there is no Số dư ban đầu, the dashed "Số dư ban đầu" button stays under the list (as today) and opens 7.1.
  - 7.4 (new page, route `/savings/:walletId`, depth 2; back → 7.0): header ‹ wallet name; a pencil button (`icb`) only for a wallet the user made (→ 7.2), none for Quỹ chung. A white card: "Số dư", the balance (34px, 800), "Gửi +X · Rút −Y" (muted; the base is not in Gửi). Then "Lịch sử": the wallet's transfers newest first as the current 7.0 rows (`mcard`: dl/ul tile, period name, "<date> · Gửi vào / Rút ra", amount, ›; a tap opens the period on Thu nhập, R6.5); for Quỹ chung the Số dư ban đầu row pinned last (opens 7.1). A wallet with no transfers shows only the card.
  - 7.1 Số dư ban đầu becomes a **centred dialog** (was a sheet): title "Số dư ban đầu", the amber amount box, buttons Hủy / Lưu. Amount > 0; it belongs to Quỹ chung. Opened from the 7.0 button (create) or the base row of Quỹ chung's 7.4 (edit: the amount filled in, plus a red Xóa, as the current sheet).
  - 7.2 Thêm / Sửa ví (sheet; desktop: the centred dialog): header title "Thêm ví" / "Sửa ví", in edit mode a red trash button left of ✕ (as 5.6, `hd-del`) → 7.3. Body: the large icon tile (pig, wallet colour) beside the field "Tên ví" (required), then the 5.6 colour window (two scrolling lines, `.pk.sw`), then Lưu. A new wallet starts with an empty name and the first colour not used by another wallet (amber counts as used by Quỹ chung). (P47 adds the goal box.)
  - 7.3 Xóa ví (dialog, the 5.7 layout): trash icon, title "Xóa ví “<name>”?", one centred muted line "Số dư trong ví sẽ được chuyển về Quỹ chung", buttons Hủy / Xóa (danger). Xóa: `removeWallet`, back to 7.0, undo toast.
- **Changes:**
  1. `src/screens/S7_0_Savings/S7_0_Savings.tsx`: drop the period card and the transfer list (phone part); add the wallet list. New `S7_4_Wallet.tsx`, `S7_2_WalletSheet.tsx`, `S7_3_DeleteWallet.tsx`; `S7_1_BaseSheet.tsx` → a dialog (rename to `S7_1_BaseDialog.tsx` if the repo's naming asks for it). `src/routes.tsx`: `{ num: '7.4', path: '/savings/:walletId', depth: 2 }`.
  2. Styles in `src/styles/components.css` (app px): list card `background #fff; border 1.5px solid var(--border); border-radius 18px; overflow hidden`; row `padding 12px 13px; gap 12px; border-top 1px solid var(--border)` (none on the first); icon tile 39px, radius 12px, icon 22px; name 17.5px 700 with ellipsis; balance 18px 800; ＋ Ví mới row theme colour, 17px 600. 7.4 card `border-radius 18px; padding 14px 17px`.
  3. i18n `src/i18n/locales/vi/savings.json`: add `wallets: "Ví tiết kiệm"`, `newWallet: "Ví mới"`, `mainWallet: "Quỹ chung"`, `history: "Lịch sử"`, `walletSheet: { add: "Thêm ví", edit: "Sửa ví", name: "Tên ví", delete: "Xóa ví" }`, `deleteWallet: { title: "Xóa ví “{{name}}”?", moved: "Số dư trong ví sẽ được chuyển về Quỹ chung", deleted: "Đã xóa ví" }`; remove `activePeriod`.
- **Remove:** the period card and transfer list of 7.0 (phone); the 7.1 sheet layout.
- **Tests and docs:** unit tests for the new screens' logic if the repo tests screens; e2e: 7.0 shows wallets, add a wallet, open 7.4, delete a wallet moves its transfers to Quỹ chung. `docs/screens.md`: 7.0 row text, 7.1 "Dialog", new rows 7.2 Add / Edit Wallet (Sheet), 7.3 Delete Wallet (Dialog), 7.4 Wallet (Page, `/savings/:walletId`). CHANGELOG.

## P45. 7.0 Savings (desktop): full-width total, wallet table with sliding history · status: todo · needs P43, P44
- **Wireframe:** `wireframes/savings.html#d7-0`, `#d7-0b` (`wireframes-desktop.html#/savings`, `?w=main` opens Quỹ chung); registry "Savings wallets" → Desktop, "Savings goal per wallet" → Desktop 7.0.
- **Behavior:**
  - Total card across the full width (`card p`, padding 14px 16px): grid `1.2fr 1fr 1fr`, gap `10px 28px`. Left: "Tổng tài sản" (muted) and the total (34px, 800). Then two blocks, each with a 1px `--border` line on its left and 18px padding: a line with the 12px swatch (radius 4px) and the label (Hiện có in `--t-acc`, Tiết kiệm in amber), the amount (22px, 800), a muted note: Hiện có "<share>% · Số dư <period name>", Tiết kiệm "<share>% · <n> ví". The two-part bar (12px) spans the card under all three. No period card.
  - Wallet table (`card`, 16px gap above), fixed layout, columns: Ví tiết kiệm 26% · Gửi vào 130px · Rút ra 130px · Số dư 130px · Mục tiêu (the rest) (110px each below 1200px window width). The table's first and last cells use 16px padding, so its edges line up with the total card. Wallet row: a chevron (turns 90° when open, 0.25s), the icon tile and name (Quỹ chung row: `#FFFBEB` background, 3px `#F59E0B` inset edge on the first cell, name 800, icon ring); Gửi vào in green with +, Rút ra in red with −, a 0 as muted "0"; Số dư bold. Hovering a wallet the user made shows a pencil after its name (→ 7.2 dialog; **no tooltip**, keep an `aria-label`); Quỹ chung has none. Last row: "＋ Ví mới" (the dashed `addcat` button, auto width).
  - A click on a wallet row slides its history open under the row (grid-template-rows 0fr → 1fr, 0.3s; no re-render or reload); another click closes it; one wallet open at a time. History rows use the same columns at full width: first cell indented 48px with the date (muted, 110px) then the period name; a deposit's amount (green, +) under Gửi vào, a withdrawal's (red, −) under Rút ra, an empty one shows a muted "—"; the Số dư cell of a transfer stays empty; Quỹ chung's Số dư ban đầu is the last history row, its amount under Số dư, edited in place (as today). A click on a transfer opens its period on Thu nhập.
  - Cards are as tall as their content (no stretching to the window).
- **Changes:** `src/screens/S7_0_Savings/S7_0_Savings.tsx` desktop branch; styles in `src/styles/desktop.css` (the wireframe classes `.tot`, `.wtab`, `.wcell`, `.wh`, `.whist` in `wireframes-desktop.html` carry the exact rules). i18n: `savings.walletCount: "{{count}} ví"`, `savings.balanceOf: "Số dư {{name}}"`.
- **Remove:** the desktop transfers table (Ngày, Kỳ, Loại, Số tiền) and its Số dư ban đầu row.
- **Tests and docs:** `e2e/desktop.spec.ts`: 7.0 opens a wallet's history. CHANGELOG.

## P46. 5.10 wallet field and Chọn ví list; per-wallet limit; Thu nhập rows; desktop Thu nhập · status: todo · needs P43
- **Wireframe:** `wireframes/savings.html#s5-10`, `#s5-10b`, `#s5-10c`; `wireframes/period.html#s5-1b`, `#d5-9` (`wireframes-desktop.html#/period?tab=inc`); registry "Savings wallets" → 5.10, 5.1, Desktop.
- **Behavior:**
  - 5.10: under Gửi vào / Rút ra, the field "Ví" (built like the date field): colour dot (10px) of the chosen wallet, its name, its balance without the edited entry at the right (muted, 600, just before ▾), ▾. It replaces the "Quỹ tiết kiệm <amount>" line. A tap opens **"Chọn ví"**, a sheet on top of 5.10: the wallet list of 7.0 (same rows, Quỹ chung highlighted) with each balance and a ✓ on the chosen one (the chosen row tinted with `--t-acc-l`); a tap chooses and closes; the list scrolls inside the sheet; "＋ Ví mới" opens 7.2 and comes back to 5.10 with the new wallet chosen. A new entry starts on the wallet used last (Quỹ chung the first time); remember it per device.
  - Rút ra above the chosen wallet's balance: the error "Vượt quá số dư của ví" under the amount, Lưu disabled; changing the wallet re-checks. Editing a transfer can move it to another wallet (both wallets checked).
  - 5.1 Thu nhập (phone): the Gửi tiết kiệm button's second line "<n> ví · <Tiết kiệm>" (was "Quỹ <amount>"); a savings row reads "Gửi vào <wallet>" / "Rút từ <wallet>" (was the fixed "Gửi tiết kiệm" / "Rút tiết kiệm").
  - Desktop Thu nhập sheet: a savings row shows its wallet in the Mô tả cell (icon tile + name); that cell is a wallet picker like the category picker (the wallet list, ending with ＋ Ví mới). A new savings row starts on the wallet used last. A withdrawal above the wallet's balance is refused with a toast "Ví chỉ còn <amount>". The right panel on Thu nhập is "Ví tiết kiệm": the total, "Gửi +X · Rút −Y", one line per wallet (icon tile, name, balance), and the "Mở Tiết kiệm ›" button.
- **Changes:** `src/screens/S5_0_PeriodDetail/S5_10_TransferSheet.tsx` (field, new `S5_10_WalletPicker.tsx` sheet), `S5_1_Logging.tsx` / `src/components/EntryRow.tsx` (row text, button line), `desktop/LogSheet.tsx` (Mô tả picker, toast, limit), `desktop/GoalsRail.tsx` (panel). i18n: `detail.transfer.wallet: "Ví"`, `detail.transfer.chooseWallet: "Chọn ví"`, `detail.transfer.rowIn: "Gửi vào {{wallet}}"`, `detail.transfer.rowOut: "Rút từ {{wallet}}"`, `common.overWallet: "Vượt quá số dư của ví"`, `common.walletOnly: "Ví chỉ còn {{amount}}"`, the 5.1 button line `"{{count}} ví · {{amount}}"`; `common.overFund` and `common.savingsFund` go when nothing uses them.
- **Tests and docs:** unit tests for the per-wallet limit; e2e: deposit into a chosen wallet, withdrawal over a wallet's balance is refused. `docs/screens.md` 5.10 row. CHANGELOG.

## P47. Savings goal per wallet · status: todo · needs P43, P44, P45
- **Wireframe:** `wireframes/savings.html#s7-0`, `#s7-2`, `#s7-4b`, `#d7-0`; registry "Savings goal per wallet".
- **Behavior:** a wallet the user made may have a goal, "Mục tiêu tiết kiệm", set in 7.2 (an amount box under the colours, theme tint; empty or 0 = no goal; the box looks the same filled or empty, as 5.6). Progress = balance ÷ goal, rounded down, shown 0–100% (above the goal stays 100%; a negative balance shows 0%). **Quỹ chung has no goal.**
  - 7.0 phone: a wallet with a goal shows a 6.5px bar (radius 12px, track `#e9eef3`) under its name in the wallet colour (`PALETTE[color].solid`), and "/ <goal>" (13.5px, muted, 500) under its balance. Sample: Mua xe 3.000 / 10.000, 30%; Du lịch 0 / 5.000.
  - 7.4: under the balance, a dashed `--border` line (12px above and below), "Mục tiêu <goal>" left and "<percent>%" right (15px, muted, values bold), a 10px bar in the wallet colour, "Còn <goal − balance>". **Reached** (balance ≥ goal): the bar full and green (`--income`), "Đã đạt mục tiêu" instead of Còn; a later withdrawal brings it back.
  - Desktop 7.0: the Mục tiêu column: the bar (8px, fills the free space, min 56px; green when reached), then "<percent>%" right-aligned in a 40px slot (muted, 13px) and the goal amount right-aligned in a 72px slot (600, tabular figures), so percentages and goal amounts line up row to row; 40px padding before the column (20px below 1200px); empty for wallets without a goal and for history rows.
- **Changes:** `S7_2_WalletSheet.tsx` (goal box), `S7_0_Savings.tsx`, `S7_4_Wallet.tsx`, `src/domain/savings.ts` (`walletProgress(d, id)`). i18n `savings.goal: { label: "Mục tiêu tiết kiệm", short: "Mục tiêu", left: "Còn {{amount}}", reached: "Đã đạt mục tiêu" }`.
- **Tests and docs:** unit tests for the progress rule (rounding, cap, negative, reached). CHANGELOG.

## P48. A deposit cannot exceed the period's Số dư · status: todo
- **Wireframe:** `wireframes/savings.html#s5-10d`; registry "Deposit limited by the period's money"; decision D64 (replaces D61), rule R6.4.
- **Behavior:** a deposit (Gửi vào) is at most the period's **Số dư** (Thu − Chi; not Còn lại) without the entry being edited: `limit = soDu(p) − transferSigned(existing)` for an existing transfer, `soDu(p)` for a new one. Sample: Tháng 10/2026, Số dư 10.500: a new 12.000 is refused, 10.500 is allowed; editing the existing 3.000 deposit allows up to 13.500. A period with Số dư ≤ 0 cannot deposit. Phone 5.10: above the limit, the error "Vượt quá số dư của kỳ" under the amount and Lưu disabled; it re-checks when the amount, the direction or the entry changes. Desktop Thu nhập row: Enter on such a deposit is refused with the toast "Kỳ chỉ còn <limit>" and the row stays open. Not checked: expenses, incomes and withdrawals that later bring Số dư below 0; existing data is kept as it is.
- **Changes:** `src/domain/savings.ts` (`depositLimit(p, existingId?)`), `S5_10_TransferSheet.tsx`, `desktop/LogSheet.tsx`. i18n `common.overPeriod: "Vượt quá số dư của kỳ"`, `common.periodOnly: "Kỳ chỉ còn {{amount}}"`.
- **Tests and docs:** unit tests (new, edit, direction switch, Số dư ≤ 0). CHANGELOG.

## P49. Desktop 5.1: category filter as a dropdown · status: todo
- **Wireframe:** `wireframes/period.html#d5-1`, `#d5-9`; registry "Desktop 5.1 category filter as a dropdown".
- **Behavior:** in the sheet toolbar, after "Lọc mô tả…", one field replaces the chips: "Tất cả danh mục" (muted; "Tất cả loại" on Thu nhập) or the chosen category's tile and name, then ▾ at the right; a theme border while a category is chosen. A click opens a list under it (the category picker's look): "Tất cả danh mục" with the period's entry count first, then each category with entries in this period (tile, name, count right, muted), a ✓ on the current choice. A click chooses, closes and filters (one at a time); Esc or a click outside closes it unchanged. Categories without entries are not listed. Switching tab resets it to Tất cả. Field: height 32px, padding 0 10px, radius 9px, `--border`, 13px 600, min width 190px; list min width 240px, max height 360px.
- **Changes:** `desktop/LogSheet.tsx` (the `chips` block → a field and a `Popover` list), `src/styles/desktop.css` (`.chips`, `.fchip` go). i18n `detail.sheet.allCategories: "Tất cả danh mục"`, `detail.sheet.allKinds: "Tất cả loại"`; `detail.sheet.all` goes if unused.
- **Tests and docs:** `e2e/desktop.spec.ts` if it clicks a chip. CHANGELOG.

## P50. Desktop 5.0: totals row aligned with the sheet and the panel · status: todo
- **Wireframe:** `wireframes/period.html#d5-1`, `#d5-9`; registry "Desktop 5.0 totals row lines up with the columns below".
- **Behavior:** the row Còn lại · Thu · Chi · Số dư uses the columns of `.pp` below it: Còn lại, Thu and Chi share the sheet's width (1.3 : 1 : 1, 10px apart), so Chi ends where the sheet ends; Số dư is as wide as the goals panel (300px, 14px gap). It stays the same when the panel is hidden. Below 1100px: 3 : 1, the three inner cards equal.
- **Changes:** `desktop/PeriodBar.tsx`: wrap the first three `sc` in `<div className="s3">`; `src/styles/desktop.css`: `.strip { grid-template-columns: minmax(0, 1fr) 300px; gap: 14px }`, `.strip .s3 { display: grid; grid-template-columns: 1.3fr 1fr 1fr; gap: 10px; min-width: 0 }`, and in the 1100px query `.strip { grid-template-columns: 3fr 1fr } .strip .s3 { grid-template-columns: 1fr 1fr 1fr }`.
- **Tests and docs:** none beyond a look at 1440 and 1024. CHANGELOG.

## Open for the user
Decisions made while building the desktop layout, to confirm or reverse:
- 4.0 has no "Đóng kỳ" row action (a period is closed only by creating the next one, 4.3).
- On the Thu nhập sheet the Loại of an existing row cannot change; savings rows have no description; "Không nguồn gốc" in a new row clears and greys the description (R3.1); incomes accept a minus sign (D60).
- Thống kê keeps the app's ring with its legend; the frame `#d5-3` still draws bars with %: redraw the frame as the ring.
- The 6.0 jump list was not checked visually against the frame; 6.0 keeps the phone's top blocks.
- `e2e/desktop.spec.ts` passes against the dev server (`E2E_BASE_URL=http://localhost:5174/`); the default port 4174 needs `APP_ORIGIN` of the service to list it.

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
- P32 sign-in screens always orange: `3b542bd`
- P33 desktop sign-in landing page with a floating card: `fa74c4b` (card brand row, no password hint, invite code: `96d6cfa`, `6262962`)
- P34 live previews (preview mode, looping demo, silver devices): `5a32c99`
- P35 user comments from `docs/user-comments/`: `8289e36`
- P31 desktop parts: 8.0 / 8.1 switch and split screen `6aedd26`; 7.0 transfers table, Số dư ban đầu in place `f8ace8f`; 6.0 jump list, in-place values and Email, theme grid, file drop `7f323ea`; Mục tiêu target in place `6e73639`; Thống kê hover crosshair `4c190c4`; new-account sidebar fix `c80d865`, `0d3c300`
- P42 clean URLs, BrowserRouter: `d7cee0a`
- P38 sign-up blank start, tappable Mã mời tip: `12b3481`
- P39 more space between label and input in the auth forms: `0b93c3f`
- P40 round split theme swatches on the landing page: `9c71948`
- P41 landing page keeps its reading position on reload: `2e7f14f`
- P36 welcome page `/welcome`: `0dabf5b`
- P37 sign-in / sign-up popup on `/welcome`: `dbaa561`
- 5.6 Add / Edit Category redesign (built without a plan item): `03bc22b`
- Desktop fixes built without a plan item: page background fills the window, 5.0 sheet without the inner rounded box or scrollbar gutter, sheet and panel as tall as their content, 40px "＋ Danh mục", Tổng row highlighted, clearer card edges: `97d1f73`
