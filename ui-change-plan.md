# UI change plan

Based on: UI commit `1449882` (daily-expense-ui) · wireframe commit `40d0976` (daily-expense-prototype) · 2026-11-06

How to use: read `screens/wireframes.html` (open it through a local server, e.g. `python -m http.server` in
`screens`) next to this file; every item names its frame anchors (`#s5-1` …). Implement the items in the order
below. When an item is done, tell the user, so the next run of the `plan-ui-changes` skill marks it implemented and removes
it from the wireframe's planned list. Frame sizes: the wireframe phone is 300px wide, so most sizes are the app's ×0.77;
values below are already converted to the app's px unless marked "wireframe px".

Every item also needs, per the UI repo's CLAUDE.md: a line in `CHANGELOG.md` under the newest block (2.0.2), `npx tsc --noEmit`
and `npm test`, `docs/screens.md` rows kept in step (retired numbers stay retired), no explanatory text on screen.

## Order and dependencies
1. **P8** icons first: P10, P12, P13, P14 and P15 draw Material icons through its `Icon` component.
2. **P9** theme tokens: P7, P10, P11, P12, P13, P15 read them; no visible change on its own.
3. **P7, P10, P11, P12** in any order (independent of each other).
4. **P13** goals grid / list (uses P8's icons; creates `src/state/devicePrefs.ts`).
5. **P14** theme picker (needs P9; recolors what P7 and P10–P13 built; schema v3).
6. **P15** update notice (needs P8's icon; uses `devicePrefs.ts` from P13).

## P7. Day total badge in each day header · status: todo
- **Wireframe:** frames `#s5-1`, `#s5-1b`, `#s5-0p`, `#toast` (the `.dsum` pill in every day box).
- **Behavior:** every day box on 5.1 (both toggles, active and past periods) shows, right-aligned in its header, the signed sum of that day's rows as a pill in the theme's day-total color (Xanh ngọc: `#0F766E`, white text, fully rounded). Chi tiêu: the sum of the day's expenses, shown with the same sign as the rows (e.g. −162). Thu nhập: incomes and savings rows together, each with the sign its row shows (income +, deposit −, withdrawal +), so a mixed day can be positive (+18.750). The pill never turns red (the large-amount threshold applies to rows only).
- **Changes:**
  1. `src/components/EntryRow.tsx` `DayBox`: add a `total: number` prop and render `<div className="day">{dayLabel(date)}<span className="dsum">{signed(total)}</span></div>` (`signed` from `domain/money`; for expenses pass the negated sum, since `minus()` is what the rows use).
  2. `src/screens/S5_0_PeriodDetail/S5_1_Logging.tsx`: both `DayBox` calls pass `total`: expenses `-sum(g.items.map(e => e.amount))`; the income toggle sums each item with its row sign (transfer: deposit negative, withdrawal positive; income: positive; reuse whatever `TransferRow` uses to pick the sign).
  3. `src/styles/components.css`: `.daybox .day { display: flex; justify-content: space-between; align-items: center; padding-bottom: 4px; }` and `.daybox .dsum { background: var(--t-dsum); color: var(--t-dsum-ink); border-radius: 999px; padding: 2px 10px; font-size: 12px; }` (wireframe px: 1px 8px, 11px; the tokens come from P9).
- **Remove:** nothing.
- **Tests and docs:** a unit test for the sum helper (expense day −162; income day with a 3.000 deposit and a 21.750 income = +18.750); a render test that `DayBox` shows the badge; `docs/screens.md` row 5.1 mentions the day total; `CHANGELOG.md` line.

## P8. Material Symbols Rounded for every icon · status: todo
- **Wireframe:** every frame; the icons are an SVG sprite at the top of `<body>` in `screens/wireframes.html` (`<symbol id="m-<key>">`, each a Material Symbols Rounded path on a 24×24 viewBox).
- **Behavior:** every emoji or text glyph used as an icon becomes a Material Symbols Rounded icon in `currentColor`. Category icons (the 16 choices of the 5.6 picker, the chips on 5.2 / 5.4 / 5.7, the Sinh hoạt card) become Material icons drawn in the category's dark tone (`PALETTE[color].text`) on the same pale tile as today. Stored data does not change: a category's `icon` stays the emoji string, and the UI maps it to an icon when drawing. An emoji outside the map (old or imported data) is drawn as the emoji, as today. 👋 in "Xin chào, (name) 👋" and the ₫ logo on 8.0 stay text.
- **Changes:**
  1. New `src/components/Icon.tsx`: `export function Icon({ name, size }: { name: IconName; size?: number })` → `<svg width={size} height={size} viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">` with the path for `name`. Copy each path from the wireframe sprite (`<symbol id="m-<key>">…</symbol>`); `IconName` is the union of the keys below. Default size `1.15em` so it replaces a glyph at the same font size. No new dependency.
  2. Glyph → sprite key (Material name) → where:

     | Glyph | Key (Material Symbols Rounded) | Files |
     |---|---|---|
     | ☰ | `menu` (menu) | `S5_0_PeriodDetail.tsx` |
     | ⋯ | `more` (more_horiz) | `S5_0_PeriodDetail.tsx` |
     | ‹ | `back` (chevron_left) | `Header.tsx`, `S5_3_Statistics.tsx` (carousel) |
     | › | `chev` (chevron_right) | `S2_0_Home.tsx`, `S4_0_Periods.tsx`, `S5_3_Statistics.tsx`, `S6_0_Settings.tsx` (`.val`), `S7_0_Savings.tsx`, the Thống kê pill |
     | ▾ (5.0 title, date field) | `drop` (arrow_drop_down) | `S5_0_PeriodDetail.tsx`, `DateField.tsx` |
     | ▾ / ▸ (4.0 year open / closed) | `expand` (expand_more) / `chev` | `S4_0_Periods.tsx` |
     | ✕ | `close` (close) | `Sheet.tsx` |
     | 📝 / 🎯 (tabs) | `note` (edit_note) / `target` (track_changes) | `S5_0_PeriodDetail.tsx` `TABS` |
     | ＋ | `add` (add) | `BottomBar.tsx`, `S5_1_Logging.tsx` (Gửi tiết kiệm), `S5_4_ExpenseSheet.tsx` (Danh mục mới), `S4_0_Periods.tsx`, `S7_0_Savings.tsx` |
     | 📊 | `chart` (bar_chart) | `S5_0_PeriodDetail.tsx` |
     | 📅 | `cal` (calendar_month, outline) | `DateField.tsx`, period cards (`CalendarIcon` in `icons.tsx`) |
     | ✎ | `pen` (edit, outline) | `S2_0_Home.tsx` (`PencilIcon`) |
     | ✏️ (2.0 Ghi chép tile) | `note` | `S2_0_Home.tsx` |
     | 🐷 | `pig` (savings) | `S2_0_Home.tsx`, `S5_1_Logging.tsx`, `S5_10_TransferSheet.tsx` |
     | 🏦 / 📥 / 📤 (7.0) | `bank` (account_balance) / `dl` (download) / `ul` (upload) | `S7_0_Savings.tsx` |
     | 📥 (6.2) | `imp` (file_open, outline) | `S6_2_ImportDialog.tsx` |
     | 🗑 | `trash` (delete, outline) | `S4_2_DeletePeriod.tsx`, `S5_7_DeleteGoal.tsx`, `S5_10_TransferSheet.tsx`, `S7_1_BaseSheet.tsx`, 5.6 delete text |
     | 🔒 / 🚪 / 🔑 | `lock` (lock, outline) / `logout` (logout) / `key` (key, outline) | `S4_3_ClosePeriod.tsx` / `S6_0_Settings.tsx` / `S8_2_ChangePassword.tsx` |
     | ✓ | `check` (check) | `GoalCard.tsx`, 5.6 Hoàn thành |
     | ↩️ | `carry` (keyboard_return) | `S4_1_PeriodSheet.tsx` |
     | ⚙ | `gear` (settings, outline) | `S2_0_Home.tsx` |
     | ? (untracked) | `q` (question_mark) | `Ico.tsx` |

     Later items add `in` (south_west), `out` (north_east), `grid` (grid_view), `listv` (view_list), `rocket` (rocket_launch); their paths are in the same sprite.
  3. Category map in `src/components/palette.ts`: `CATEGORY_ICON: Record<string, IconName>` for the 16 `ICONS`: 🍜 `c_food` (ramen_dining), 🏠 `c_home` (home), 👨‍👩‍👧 `c_fam` (family_restroom), 🛍️ `c_shop` (shopping_bag), 🛵 `c_moped` (moped), 💊 `c_med` (medication), 🎬 `c_movie` (movie), ✨ `c_spark` (auto_awesome), 📚 `c_book` (menu_book), 🎁 `c_gift` (redeem), ✈️ `c_flight` (flight), 🐶 `c_pet` (pets), 💡 `c_idea` (lightbulb), 👶 `c_baby` (child_care), 🏋️ `c_gym` (fitness_center), ☕ `c_coffee` (coffee). `ICONS` keeps its emoji values (the stored values).
  4. `src/components/Ico.tsx`: render `<Icon name={CATEGORY_ICON[icon]} />` with `style={{ color: PALETTE[color].text }}` when the emoji is in the map, else the emoji text; the untracked tile renders `<Icon name="q" />`. Icon size 62% of the tile (sm 26px tile → 16px, md 34 → 21, lg 44 → 27).
  5. `S5_6_GoalSheet.tsx` icon picker and `S5_2_Goals.tsx` (the Sinh hoạt card's `{p.living.icon}`) draw through the same map.
  6. i18n (`src/i18n/locales/vi/*.json`): drop the glyph from the text and put the icon in JSX before it: `detail.goalSheet.complete` "✓ Hoàn thành mục tiêu" → "Hoàn thành mục tiêu"; `detail.goalSheet.delete` "🗑 Xóa danh mục này" → "Xóa danh mục này"; `periods.create` "＋ Tạo kỳ mới" → "Tạo kỳ mới". `detail.goalSheet.reopen` "↺ Mở lại mục tiêu" is not drawn on the wireframe: unchanged.
  7. Sizes: an icon replaces its glyph at the glyph's current font size (×1.15 via the `1.15em` default); header round buttons 22px, the back chevron 30px, tab bar 22px, ＋ 34px. `.tabbar button i` loses `filter: grayscale(1)` (icons are already one color).
- **Remove:** `PencilIcon` and `CalendarIcon` in `src/components/icons.tsx` (the file goes if empty); the glyphs above from JSX and i18n.
- **Tests and docs:** a unit test that every entry of `ICONS` has a `CATEGORY_ICON` key and that `Ico` falls back to the emoji for an unknown one; update tests that find buttons by glyph text (☰, ⋯, ＋, ✕) to use their `aria-label`s; e2e selectors likewise. `CHANGELOG.md` line.

## P9. Theme tokens · status: todo
- **Wireframe:** the `:root{--t-…}` block and the `.theme-<id>` blocks in the `<style>` of `screens/wireframes.html` (comments "theme tokens (6.4)" and "6.4 themes").
- **Behavior:** no visible change: Xanh ngọc's tokens equal today's colors. Afterwards a class `theme-<id>` on `<html>` recolors the summary card, ＋, the bottom bar, the slider, the day totals, the main buttons and the 6.4 preview (P14 sets it).
- **Changes:**
  1. `src/styles/tokens.css`: add the defaults to `:root`: `--t-card: var(--grad-teal); --t-card-sh: #0d948833; --t-ink: #fff; --t-ink2: #ffffffd9; --t-chip: #ffffff33; --t-chip-ink: #fff; --t-up: #ccfbf1; --t-dn: #ffe4e6; --t-acc: #0f766e; --t-acc-l: #ccfbf1; --t-dsum: #0F766E; --t-dsum-ink: #fff; --t-fab: var(--grad-btn); --t-fab-ink: #fff; --t-fab-glow: #0d948855; --t-pri: var(--grad-btn); --t-dock: #DDF3EF; --t-dock-ink: #4F7D77; --t-dock-sh: #0f766e55;`
  2. Same file: one block per other theme, copied from the wireframe: `.theme-lime`, `.theme-mint`, `.theme-sky`, `.theme-lavender`, `.theme-peach`, `.theme-ink` (all keys above; `.theme-teal` needs no block).
  3. `src/styles/components.css`: read the tokens instead of hard-coded teal: `.sumc` background `var(--t-card)` (drop `grad-teal` from the card's class in `S5_0_PeriodDetail.tsx`) and shadow `var(--t-card-sh)`; `.lbl.on-grad`, `.sumc .bal` → `var(--t-ink2)`; `.chip-st` → `var(--t-chip)` / `var(--t-chip-ink)`; `.btn.pri` background → `var(--t-pri)`; `.fab` → `var(--t-fab)` / `var(--t-fab-ink)`, glow `var(--t-fab-glow)`; `.tabbar button.on` → `color: var(--t-acc); background: var(--t-acc-l)`; `.seg button.on` and `.hd-sub` → `var(--t-acc)`.
- **Remove:** nothing.
- **Tests and docs:** none beyond `tsc`/`npm test`; a visual check that 5.0 looks as before. No `CHANGELOG.md` line needed (no visible change).

## P10. Summary card layout · status: todo
- **Wireframe:** `#s5-1` (and every frame with the 5.0 card: `#s5-1b`, `#s5-2`, `#s5-0m`, `#s5-0p`, `#toast`, `#upd`, the 6.4 preview); CSS `.sumc`, `.sumc .top`, `.sumc .mid`, `.sumc .right`, `.chip-st`.
- **Behavior:** top line: "Còn lại" left, the Thống kê pill right (bar-chart icon, "Thống kê", chevron; opens 5.3 as today). Below: the big Còn lại number and "Số dư <b>10.500</b>" on the left; on the right "↙ Thu <b>+20.000</b>" over "↗ Chi <b>−9.500</b>" with small arrow icons. Past periods the same (the pill still opens 5.3). Numbers and their animation unchanged.
- **Changes:**
  1. `src/screens/S5_0_PeriodDetail/S5_0_PeriodDetail.tsx` `SummaryCard`: `<div className="sumc"><div className="top"><span className="lbl">{t('common:left')}</span><button className="chip-st" …><Icon name="chart" />{t('card.stats')}<Icon name="chev" /></button></div><div className="mid"><div><div className="big">…</div><div className="bal">{t('common:balance')} <b>…</b></div></div><div className="right"><div><i className="up"><Icon name="in" /></i>{t('common:income')} <b>…</b></div><div><i className="dn"><Icon name="out" /></i>{t('common:expense')} <b>…</b></div></div></div></div>`.
  2. `src/styles/components.css` (replace the `.sumc` rules): `.sumc { position: relative; border-radius: 24px; padding: 13px 18px 15px; margin-bottom: 12px; color: var(--t-ink); background: radial-gradient(130% 110% at 105% -10%, #ffffff40, transparent 55%), var(--t-card); box-shadow: 0 10px 22px var(--t-card-sh); }` · `.sumc .top { display: flex; justify-content: space-between; align-items: center; min-height: 28px; }` · `.sumc .lbl { color: var(--t-ink2); font-size: 13px; }` · `.sumc .mid { display: flex; justify-content: space-between; align-items: flex-end; }` · `.sumc .big { font-size: 30px; font-weight: 800; line-height: 1.1; letter-spacing: -.5px; }` · `.sumc .bal { font-size: 12px; color: var(--t-ink2); margin-top: 3px; } .sumc .bal b { color: var(--t-ink); }` · `.sumc .right { display: flex; flex-direction: column; gap: 3px; align-items: flex-end; font-size: 13px; color: var(--t-ink2); } .sumc .right div { display: flex; align-items: center; gap: 5px; } .sumc .right b { color: var(--t-ink); }` · arrow icons 16px, `.sumc .up { color: var(--t-up) } .sumc .dn { color: var(--t-dn) }` · `.chip-st { display: inline-flex; align-items: center; gap: 4px; padding: 4px 10px 4px 9px; border-radius: 999px; background: var(--t-chip); color: var(--t-chip-ink); font-size: 11px; font-weight: 700; }` with 16px icons.
- **Remove:** the old `.sumc` / `.sumc .right` text-align rules and `margin-top` on `.chip-st`; "📊" and "›" in the pill (P8 covers them if done first).
- **Tests and docs:** a render test that the card shows Còn lại, Số dư, Thu, Chi and that the pill links to `/periods/:id/stats`. `CHANGELOG.md` line.

## P11. Chi tiêu / Thu nhập slider as a pill track · status: todo
- **Wireframe:** `#s5-1`, `#s5-1b`, `#s5-0p`, `#toast` (`.seg` with `<em>` count badges), `#s5-10`, `#s5-10b` (Gửi vào / Rút ra, no counts).
- **Behavior:** the toggle is a fully rounded track with a white sliding pill; each side shows its label and the count as a small badge ("Chi tiêu (40)" becomes "Chi tiêu" + badge 40). The active side's text and badge take the theme accent (badge: accent background, white number); the inactive badge is grey. The slide animation stays.
- **Changes:**
  1. `src/i18n/locales/vi/detail.json`: `log.expenses` "Chi tiêu ({{n}})" → "Chi tiêu"; `log.incomes` "Thu nhập ({{n}})" → "Thu nhập".
  2. `S5_1_Logging.tsx`: `<button …>{t('log.expenses')} <em>{p.expenses.length}</em></button>` and the same for incomes (`incomeItems.length`).
  3. `src/styles/components.css`: `.seg { border-radius: 999px; background: #e9eef3; }` · `.seg::before { border-radius: 999px; box-shadow: 0 1px 3px #0f172a1f; }` · `.seg button { border-radius: 999px; display: flex; align-items: center; justify-content: center; gap: 6px; font-size: 13px; color: #64748b; }` · `.seg em { font-style: normal; font-size: 12px; font-weight: 700; line-height: 1.6; padding: 0 7px; border-radius: 999px; background: #cbd5e180; }` · `.seg button.on { color: var(--t-acc); } .seg button.on em { background: var(--t-acc); color: #fff; }`. 5.10's toggle uses the same `.seg` and gets the track for free.
- **Remove:** the `({{n}})` part of the two keys.
- **Tests and docs:** update any test that looks for "Chi tiêu (n)"; `CHANGELOG.md` line.

## P12. Floating bottom bar · status: todo
- **Wireframe:** `#s5-1`, `#s5-1b`, `#s5-2`, `#s5-2b`, `#s5-0m`, `#toast`, `#upd` (bar with ＋), `#s5-0p` (two tabs, no ＋); CSS `.dock`, `.dock .tb`, `.dock .fab`.
- **Behavior:** the bar no longer spans the bottom edge: it is a rounded bar floating above the page, inset from the sides, in the theme's light tone (Xanh ngọc `#DDF3EF`; never black, Mực included). Tabs Ghi chép / Mục tiêu with icon + label in the theme's muted tone; the active tab is a white pill with the accent color. ＋ is a round button in the middle slot, raised above the bar, with a ring in the page background and a soft glow. A past period has the two tabs only (no slot). Tabs, ＋ actions and the exit animation are unchanged. No dome (`.tabbar::before`) any more.
- **Changes:**
  1. `src/components/BottomBar.tsx`: `nav` class `dock fixed-col` (+ ` flat` without slot); tabs `<button className={on ? 'tb on' : 'tb'}><Icon name={t.icon} />{t.label}</button>` (P8 icons `note` / `target`); the middle slot stays an empty `span.fab-slot` under the raised ＋ (`Raise` unchanged).
  2. `src/styles/components.css`: `.dock { bottom: calc(16px + env(safe-area-inset-bottom)); width: calc(100% - 32px); max-width: calc(var(--col) - 32px); height: 64px; border-radius: 32px; background: var(--t-dock); display: flex; align-items: center; padding: 0 6px; box-shadow: 0 12px 28px -14px var(--t-dock-sh), 0 0 0 1px #0f172a0a; z-index: 10; }` · `.dock .tb { flex: 1; height: 52px; border-radius: 26px; display: flex; align-items: center; justify-content: center; gap: 6px; font-size: 12.5px; font-weight: 600; color: var(--t-dock-ink); }` with 22px icons · `.dock .tb.on { background: #fff; color: var(--t-acc); box-shadow: 0 1px 3px #0f172a14; }` · `.fab-slot { width: 76px; }` · `.fab-wrap { bottom: calc(34px + env(safe-area-inset-bottom)); }` · `.fab { width: 64px; height: 64px; background: var(--t-fab); color: var(--t-fab-ink); box-shadow: 0 0 0 6px var(--bg), 0 10px 22px var(--t-fab-glow); }` with a 34px `add` icon. (Wireframe px: inset 12, height 56, radius 28, ＋ 56 raised 14.)
  3. `src/styles/base.css`: `.page.with-bar { padding-bottom: 120px; }`; keep the toast above the bar (its bottom at least 100px + safe area).
- **Remove:** `.tabbar`, `.tabbar button…`, `.tabbar::before` (dome), `.tabbar.flat` rules; the grayscale filter on tab icons.
- **Tests and docs:** `src/components/BottomBar.test.ts` (slot with ＋, no slot for past periods); e2e selectors on `.tabbar`; `docs/screens.md` row 5.0 "bottom bar (Ghi chép · ＋ · Mục tiêu)" → "floating bottom bar (…)". `CHANGELOG.md` line.

## P13. 5.2 goals as blocks or a list · status: todo
- **Wireframe:** `#s5-2` (blocks, default), `#s5-2b` (list); CSS `.goal-totals`, `.vsw`, `.gtiles`, `.gtile`, `.gring`.
- **Behavior:** on the "Đã chi 6.400 / mục tiêu 6.800" line, a two-button switch sits on the right: grid icon (blocks) and list icon (list); the active one is a white pill in the accent color. **Blocks are the default.** One press switches; the choice is kept on this device (also after a restart) and applies to every period. Blocks: two per row, each a white tile with a ring (the spent share of the target, capped at 100%, in the bar's status color: red over, green met, yellow under; `barColor`) around the category icon in its dark tone, then the name and "spent / target" (spent as the red `over` badge when over). A done goal is dimmed with a green ✓ badge on the ring. Tapping a block opens 5.6 like the list row. List: today's `GoalCard` rows, unchanged. The Sinh hoạt card above stays as it is in both views. Past periods: same views, blocks not openable (as rows today).
- **Changes:**
  1. New `src/state/devicePrefs.ts`: `getPref(key)` / `setPref(key, value)` on `localStorage` (keys prefixed `se.`), each in try/catch, returning null when storage is unavailable. Key `goalsView`: `'grid' | 'list'`, default `'grid'`.
  2. `src/screens/S5_0_PeriodDetail/S5_2_Goals.tsx`: state from `getPref('goalsView') ?? 'grid'`; the totals line becomes `<div className="s goal-totals"><span>…as today…</span><span className="vsw"><button className={grid ? 'on' : ''} aria-label={t('goals.viewGrid')}><Icon name="grid" /></button><button className={grid ? '' : 'on'} aria-label={t('goals.viewList')}><Icon name="listv" /></button></span></div>`; grid → `<div className="gtiles">{goalsOf(p).map(g => <GoalTile …/>)}</div>`, list → today's `GoalCard`s.
  3. New `GoalTile` in `src/components/GoalCard.tsx` (shares `BAR`, `pct`, `barColor`): `<button className={'gtile' + (g.done ? ' done' : '')}><span className="gring" style={{ '--p': pct(spent, g.target), '--rc': BAR[color] }}>{category icon, color PALETTE[g.color].text}{g.done && <span className="ok"><Icon name="check" /></span>}</span><b className="t">{g.name}</b><span className="t"><b className={color === 'red' ? 'over' : ''}>{money(spent)}</b> <span className="s">/ {money(g.target)}</span></span></button>`.
  4. `src/i18n/locales/vi/detail.json`: add `goals.viewGrid` "Dạng lưới", `goals.viewList` "Dạng danh sách" (aria-labels only, nothing shown).
  5. `src/styles/components.css`: `.goal-totals { display: flex; justify-content: space-between; align-items: center; }` · `.vsw { display: flex; gap: 3px; background: #e9eef3; border-radius: 12px; padding: 3px; }` · `.vsw button { width: 34px; height: 29px; border-radius: 9px; display: flex; align-items: center; justify-content: center; color: #64748b; }` (21px icons) · `.vsw button.on { background: #fff; color: var(--t-acc); box-shadow: 0 1px 2px #0f172a1f; }` · `.gtiles { display: grid; grid-template-columns: 1fr 1fr; gap: 9px; }` · `.gtile { text-align: left; background: #fff; border: 1.5px solid var(--border); border-radius: 18px; padding: 12px 13px; } .gtile.done { opacity: .5; } .gtile .t { display: block; margin-top: 8px; }` (name 14px/700, ellipsis; amounts 13px) · `.gring { position: relative; width: 52px; height: 52px; display: flex; align-items: center; justify-content: center; }` · `.gring::before { content: ''; position: absolute; inset: 0; border-radius: 50%; background: conic-gradient(var(--rc) calc(var(--p) * 1%), #f1f5f9 0); mask: radial-gradient(farthest-side, transparent calc(100% - 6px), #000 calc(100% - 5.5px)); }` (25px icon) · `.gring .ok { position: absolute; right: -4px; top: -4px; width: 21px; height: 21px; border-radius: 50%; background: #16a34a; color: #fff; display: flex; align-items: center; justify-content: center; }` (14px check). Add `.gtile` to the press-scale and `.ro` pointer-events rules next to `.goal`.
- **Remove:** nothing (the list stays).
- **Tests and docs:** tests: default grid, the switch flips and persists (`devicePrefs` with storage available and unavailable), a block's ring percent caps at 100, done tile shows ✓; `docs/screens.md` row 5.2 mentions the two views; `CHANGELOG.md` line.

## P14. Theme picker (6.0 Chủ đề → 6.4) · status: todo
- **Wireframe:** `#s6-0` (section Giao diện, row Chủ đề with the theme dot), `#s6-4` (opened: current theme, Áp dụng disabled), `#s6-4b` (previewing Trời xanh); CSS `.thdot`, `.tpv`, `.thl`, `.thi`, `.th-apply` and the `.theme-<id>` blocks; registry row 6.4; demo data in `screens/sample-data.md` "Theme preview (6.4)".
- **Behavior:**
  - 6.0 gets a section **Giao diện** between Cảnh báo and Tài khoản with one row **Chủ đề**; on its right a round dot split diagonally into the current theme's two swatch colors (no ›). The row opens 6.4.
  - 6.4 **Chủ đề** (page, ‹ back to 6.0): on top a shrunk copy of the Ghi chép page (header, summary card, slider, two day boxes, bottom bar with ＋) showing the fixed demo period "Kỳ mẫu", never the user's data; at the bottom a horizontal row of the 7 themes as round swatches with their names; under it **Áp dụng**.
  - The row opens with the theme in use centered and ringed; Áp dụng is disabled. Swiping the row snaps a theme to the center and selects it (a tap on a swatch selects it and scrolls it to the center); the preview and Áp dụng take the selected theme at once; the rest of the page keeps the current theme.
  - Áp dụng saves the theme with the account (it follows the user to other devices), recolors the whole app, goes back to 6.0 (its dot shows the new theme) and shows the toast "Đã đổi chủ đề". ‹ leaves without saving.
  - A theme recolors the summary card, ＋, the bottom bar, the slider, the day totals and the main buttons; category colors and the red / green amounts stay.
  - Themes, in row order (id · name · swatch colors): `teal` Xanh ngọc `#2dd4bf`/`#0f766e` (default, today's look) · `lime` Chanh nhạt `#E3F4B5`/`#8CC63F` · `mint` Bạc hà & chanh `#C8F0E1`/`#1FA572` · `sky` Trời xanh `#D9E7FF`/`#2F6BFF` · `lavender` Oải hương `#E6DFFF`/`#6C4CF1` · `peach` Đào & đất nung `#FFDCC8`/`#F26B3A` · `ink` Mực `#18181B`/`#CBF46A`.
- **Changes:**
  1. **Stored data, schema v3** (follow CLAUDE.md "Data format is precious" and `docs/plan-1.0.md` §5): new frozen `src/data/schema/v3.ts` = v2 plus `Settings.theme: ThemeId` (`'teal' | 'lime' | 'mint' | 'sky' | 'lavender' | 'peach' | 'ink'`); `current.ts` → v3, `CURRENT_VERSION = 3`; `src/data/migrations/v2_to_v3.ts` sets `settings.theme = 'teal'`, registered in `migrations/index.ts`; zod schema; fixture `src/data/__fixtures__/v3-sample.json`; `domain/types.ts` re-exports. The export envelope is unchanged; older exports import through the migration.
  2. `src/components/themes.ts`: `THEMES: { id: ThemeId; sw1: string; sw2: string }[]` in the order above; names from i18n.
  3. Applying: in `App.tsx` (or a store subscription), keep `document.documentElement.className` = `theme-<settings.theme>` whenever data is loaded or changes (signed out / 8.x: no class, i.e. Xanh ngọc). P9's `.theme-<id>` blocks do the rest.
  4. `S6_0_Settings.tsx`: the Giao diện section and the Chủ đề row: `<button onClick={() => nav('/settings/theme')}><span>{t('theme.row')}</span><span className="thdot" style={{ '--sw1': …, '--sw2': … }} /></button>`; `.thdot { width: 28px; height: 28px; border-radius: 50%; background: linear-gradient(135deg, var(--sw1) 0 50%, var(--sw2) 50%); box-shadow: 0 0 0 1px #0000001a; }`.
  5. New page `src/screens/S6_0_Settings/S6_4_ThemePage.tsx`, route `{ num: '6.4', path: '/settings/theme', depth: 4 }` in `src/routes.tsx`. Layout (app px): preview box centered, 242×468px, radius 28px, border 1.5px `var(--border)`, shadow `0 12px 28px #0f172a2e`, clipping an inner 390×754px render scaled by .62 (`transform-origin: 0 0`); the inner render reuses `SummaryCard`, the slider, `DayBox`/`ExpenseRow` and `BottomBar` with a demo `Period` built in code from `sample-data.md` (Kỳ mẫu, 01/11/2026 → chưa kết thúc; Còn lại 5.000, Số dư 5.200, Thu +8.000, Chi −2.800; Chi tiêu 12 / Thu nhập 1; Thứ 6 · 06/11: Ăn sáng 30 Sinh hoạt, untracked 40, Xăng xe 50 Đi lại, Cà phê 25 Sinh hoạt; Thứ 5 · 05/11: Đi chợ 120 Sinh hoạt, Quà sinh nhật 200 Mua sắm), inert (`pointer-events: none`), wrapped in `className={'theme-' + selected}`. Swatch row: full width, `overflow-x: auto; scroll-snap-type: x mandatory`, padding so the first and last can center; items 73px wide, gap 13px, `scroll-snap-align: center`; circle 57px, same diagonal split as `.thdot`; selected: `box-shadow: 0 0 0 4px #fff, 0 0 0 7px var(--sw2)` and bold name; names 13px muted, two lines max. Áp dụng: `btn pri` full width at the bottom (16px sides, above the safe area) inside the selected theme's class; disabled when `selected === settings.theme`; press → `update(d => { d.settings.theme = selected })`, on `true` → back to 6.0 and `showToast(t('theme.done'))`.
  6. i18n `src/i18n/locales/vi/settings.json`: `theme.section` "Giao diện", `theme.row` "Chủ đề", `theme.title` "Chủ đề", `theme.apply` "Áp dụng", `theme.done` "Đã đổi chủ đề", `theme.names.teal` "Xanh ngọc", `.lime` "Chanh nhạt", `.mint` "Bạc hà & chanh", `.sky` "Trời xanh", `.lavender` "Oải hương", `.peach` "Đào & đất nung", `.ink` "Mực"; the demo texts (Kỳ mẫu, Ăn sáng, Xăng xe, Cà phê, Đi chợ, Quà sinh nhật) as `theme.demo.*`.
- **Remove:** nothing.
- **Tests and docs:** migration test v2 → v3 (theme 'teal', nothing else changes) and the "fixture for every released version" test with `v3-sample.json`; import of a v2 export; a test that the html class follows `settings.theme`; 6.4: Áp dụng disabled for the current theme, enabled after selecting another, saves and returns. `docs/screens.md`: new row `6.4. | Theme | Chủ đề | Page | 6.0 → Chủ đề (`#/settings/theme`) | S6_0_Settings/S6_4_ThemePage.tsx` and 6.0's description; `CHANGELOG.md` line (mention the data format moves to version 3).

## P15. Update notice after a new version · status: todo
- **Wireframe:** `#upd` (dialog over 5.0); CSS `.dialog .ic.upd`, `.ver-badge`, `.dialog .btn.solo`; registry "Not numbered".
- **Behavior:** the first time the app starts after a new version was delivered, a dialog shows over the first page (normally 5.0): rocket icon in a round tile, "Đã cập nhật phiên bản mới", the running version in a colored badge (e.g. 2.0.2), and a full-width **OK**. OK (or a tap outside) closes it; it does not come back for that version. A device that has never stored a version (new install, new account, or the first run of the version that adds this) shows nothing and just stores the version. Only for a signed-in user, after the data is loaded; never on 8.x pages.
- **Changes:**
  1. Detection, device-side (the PWA already updates itself, `registerType: 'autoUpdate'`, and the build defines `__APP_VERSION__`): `devicePrefs` key `seenVersion` (from P13's `src/state/devicePrefs.ts`). A pure helper `shouldShowUpdate(seen: string | null, current: string): boolean` = `seen !== null && seen !== current`; when `seen === null` store `current` at once.
  2. `src/App.tsx`: inside the signed-in part (`AnimatedRoutes`, once `data` is loaded), on mount compute the helper; if true render `<Dialog onClose={ack}>` with `<div className="ic upd"><Icon name="rocket" /></div><div className="title">{t('common:update.title')}</div><span className="ver-badge">{__APP_VERSION__}</span><button className="btn pri solo" onClick={ack}>{t('common:ok')}</button>`; `ack` stores `__APP_VERSION__` as `seenVersion` and closes.
  3. i18n `src/i18n/locales/vi/common.json`: add `update.title` "Đã cập nhật phiên bản mới" and `ok` "OK".
  4. `src/styles/components.css`: `.dialog .ic.upd { background: var(--t-acc-l); color: var(--t-acc); }` (30px icon) · `.ver-badge { display: block; width: max-content; margin: 12px auto 0; padding: 4px 15px; border-radius: 999px; background: var(--t-acc-l); color: var(--t-acc); font: 700 16px ui-monospace, Consolas, monospace; }` · `.dialog .btn.solo { width: 100%; margin-top: 20px; }`.
- **Remove:** nothing.
- **Tests and docs:** unit tests for `shouldShowUpdate` (null → false and stores; same → false; different → true); `docs/screens.md` "Not numbered" gets the update notice; `CHANGELOG.md` line.

## Implemented
Built in the UI, details dropped from this plan (see `daily-expense-ui` git history):
- P1 remove 1.0 / 1.1: `45436cd`
- P2 merge 3.0 into 7.0: `2c29674`
- P3 + P4 two-tab bottom bar, Thống kê page, Cài đặt in ⋯: `e448cdc`
- P5 plain categories, schema v2: `ce131e4`
- P6 two-button dialogs: `32ba32f`
