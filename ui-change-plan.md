# UI change plan

Based on: UI commit `3fa6f8d` plus the uncommitted `S6_1_SettingSheet.tsx` (the user's own edit: the living max also changes the active period, which P23 replaces), `SwipePager.tsx`, `S5_3_Statistics.tsx` and `components.css` (daily-expense-ui) · wireframe commit: the one recorded in `daily-expense-ui/docs/wireframe-sync.md` (daily-expense-prototype) · 2026-11-07
How to use: implement the items in the suggested order; each is independent unless it names a dependency. When an item is done, tell the user, so the next run of the skill marks it implemented and removes it from the wireframe's planned list.
Sizes: the wireframe frames are the app scaled by 0.77, so a wireframe px value is about ×1.3 in the app (`wireframe px / 0.77`). Colors, ratios and texts are exact. CSS class names below are the wireframe's (`screens/wireframes.html`); the UI repo already has most of the same names in `src/styles/components.css`.

## Order and dependencies
P23 is the only open item; it has no dependency (the `.daybox` of P16 is built).

## P23. 6.0 settings in two groups; living max and highlight amount belong to the period · status: todo
- **Wireframe:** `#s6-0` (from the menu), `#s6-0p` (open period), `#s6-0q` (past period); the dimmed 6.0 behind `#s6-1`, `#s6-2`, `#s6-3`; registry line "6.0 settings in two groups".
- **Behavior:**
  - 6.0 has two boxes (white card, theme border, like a day box on 5.1), each under a bold group title. **Cài đặt cho kỳ hiện tại** (top): first line = the period's name on the left and its dates on the right ("01/10/2026 → chưa kết thúc" for the open period, "01/09/2026 → 30/09/2026" for a closed one, the same date text as the 5.0 header), then the rows "Mức sinh hoạt tối đa mong đợi" and "Tô màu khoản chi lớn từ" (each → 6.1). **Cài đặt chung** (below): one box holding Giao diện, Tài khoản and Dữ liệu as small uppercase section labels with their rows, unchanged.
  - The top group appears only when 6.0 is opened from 5.0 ⋯ → Cài đặt, for the period shown on 5.0 (open or past). Opened from the menu (2.0 ⚙) there is no period: the group is absent and the page starts with Cài đặt chung. For a past period the group shows that period's own values at 45% opacity, rows not tappable and without ›. Only the open period (the one with `end === null`) is editable.
  - Both values are stored on the period. `largeFrom` (was app-wide) now drives the red amounts on 5.1 and the red days on 5.3 of that period. A new period copies the previous period's `living` and `largeFrom`.
  - No default amount (no unit or currency is assumed): the first period of a new account has living max 0 and `largeFrom` null. A living max of 0 and a null `largeFrom` count as "not set": 6.0 shows "—" as the value. Existing users keep every value they have: the migration copies today's app-wide `largeFrom` into each period; `living.max` is already per period.
  - 6.1 (edit sheet): one amount box that may be left empty; Lưu is always enabled (not disabled on empty). Empty living max saves as 0, empty highlight saves as null. It edits the open period only.
  - Blank highlight (`largeFrom` null): no expense amount on 5.1 is red and no day on the 5.3 calendar is red (also in the Chỉ tính sinh hoạt view).
  - Living max 0 on 5.2 (an assumption of the wireframe author, not yet confirmed by the user: keep it in one small place and say so in the report): the Sinh hoạt card shows only the spent amount (no "/ 0"), is never red, and its two-tone bar splits the full width between categorized and untracked spending (scale = the amount spent). 5.0 "Còn lại" and the 5.3 charts do not use the maximum and are unchanged.
- **Changes:**
  1. Stored data, schema v4 (follow the `src/data/migrations` rules; never edit v3.ts): new `src/data/schema/v4.ts` = v3 with `Period.largeFrom: number | null` and `Settings = { theme }` (drop `livingMax` and `largeFrom`); `schema/current.ts` re-exports v4, `CURRENT_VERSION = 4`; `schema/zod.ts` (`period` gets `largeFrom: amount.nonnegative().nullable()`, `settings` loses the two amounts). New `migrations/v3_to_v4.ts`: for every period `largeFrom = settings.largeFrom`; settings becomes `{ theme: settings.theme }`; register `{ from: 3, run: v3ToV4 }` in `STEPS`. Add fixture `__fixtures__/v4-sample.json` and a test next to the existing migration tests (a v3 sample reaches v4 keeping every period's values and the theme; v1 and v2 samples reach v4; a v4 file is accepted; importing a v3 file works).
  2. `src/domain/types.ts`: `DEFAULT_SETTINGS = { theme: 'teal' }`. `src/domain/periods.ts` `buildPeriod`: drop the `settings` parameter; `living: prev ? { ...prev.living } : { max: 0, icon: '🍜', color: 'orange' }`, `largeFrom: prev ? prev.largeFrom : null`; update `ensureFirstPeriod` and its callers. `src/domain/__fixtures__/sample.ts`: schemaVersion 4 and `largeFrom: 200` on each sample period.
  3. `src/domain/daily.ts` `isHotDay(total, largeFrom: number | null)`: false when `largeFrom === null`. `src/components/EntryRow.tsx` `ExpenseRow`: `large: number | null`, class `hi` only when `large !== null && e.amount >= large`. `S5_1_Logging.tsx` and `S5_3_Statistics.tsx` read `p.largeFrom` instead of `settings.largeFrom`.
  4. `src/screens/S5_0_PeriodDetail/S5_2_Goals.tsx`: the living max 0 rule above (`max > 0` guards `over`, the "/ max" span and the bar scale).
  5. 5.0 ⋯ → Cài đặt (`S5_0_PeriodDetail.tsx`): `nav('/settings?period=' + p.id)`; the 2.0 gear keeps `nav('/settings')`. `S6_4_ThemePage.tsx`: coming back from 6.4 must keep the query (check what `useBack('/settings')` does; if it navigates by path, pass the same search string).
  6. `src/screens/S6_0_Settings/S6_0_Settings.tsx`: read `period` from the query; `p = d.periods.find(x => x.id === id)`; render the two group boxes as in the wireframe (a `daybox` with a `.day` line holding the name and the `.dsub` dates, then `.set` rows; `daybox dis` for a closed period; value `money(v)` or "—" when not set; no chevron and `disabled` when the period is closed). Replace the `SETTING_ROWS` / `rows.*.section` blocks. `S6_1_SettingSheet.tsx`: props `k: 'livingMax' | 'largeFrom'` and the period id; initial value from that period (`living.max` 0 → empty, `largeFrom` null → empty); save through `update` on the period with that id, only if it is still the active period; Lưu not disabled on empty; replace the `AmountKey = keyof Settings` type and make the doc comment say the maximum belongs to the period.
  7. i18n `src/i18n/locales/vi/settings.json`: add `groups.period` = "Cài đặt cho kỳ hiện tại" and `groups.general` = "Cài đặt chung"; keep `rows.livingMax.label` = "Mức sinh hoạt tối đa mong đợi" and `rows.largeFrom.label` = "Tô màu khoản chi lớn từ"; remove `rows.*.section` ("Sinh hoạt", "Cảnh báo"). The "—" for an unset value is a literal dash like the Email row.
  8. Styles `src/styles/components.css` (wireframe px ÷ 0.77): `.set-grp { font-size: 16px; font-weight: 800; color: var(--ink); margin: 16px 3px 6px; }`; `.daybox .set { border: 0; padding: 0 5px; background: none; }`; `.daybox .set-sec { margin: 10px 5px 3px; }` and `.daybox .set-sec.first { margin-top: 3px; }`; `.daybox .dsub { font-weight: 500; font-size: 13px; color: var(--muted); }`; `.daybox.dis .set { opacity: .45; }`. The group box is the existing `.daybox` (P16).
- **Remove:** `settings.livingMax` and `settings.largeFrom` (current schema, zod, `DEFAULT_SETTINGS`), the `rows.*.section` catalog keys, `AmountKey` as `keyof Settings`, every app-wide read of `settings.largeFrom`, `buildPeriod`'s `settings` parameter.
- **Tests and docs:** migration and fixture tests (step 1); update `periods.test.ts` (the first period starts at 0 / null; a new period copies both values), `daily.test.ts` (`isHotDay` with null), an `ExpenseRow` test (no red when null); the `e2e/accounts.spec.ts` lines that open `#/settings` still work (no period: only Cài đặt chung); add a check that ⋯ → Cài đặt shows "Cài đặt cho kỳ hiện tại" if the setup allows. `docs/screens.md` rows 6.0 (two groups, the period group only from 5.0) and 6.1 (edits the open period's value); `CHANGELOG.md` (Changed: Cài đặt has two groups and the living max and highlight amount belong to the period; Changed: no default amount for a new account).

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
- P21 5.3 several months, vertical month paging: `c58dc41` (month pager keeps the tallest month's height and clips to one month: uncommitted `SwipePager.tsx`, `S5_3_Statistics.tsx`, `components.css`)
- P22 sticky swipe between 5.0 tabs and 5.3 charts: `4ed9023`, `3fa6f8d`
