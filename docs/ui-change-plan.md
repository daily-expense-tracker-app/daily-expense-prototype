# UI change plan

Based on: UI commit `a17cf29` (daily-expense-ui) · wireframe commit `66c4b50` (daily-expense-prototype) · 2026-11-09
How to use: implement the items in the suggested order; each is independent unless it names a dependency. When an item is done, tell the user, so the next run of the skill marks it implemented and removes it from the wireframe's planned list.
Sizes: phone frames (`wireframes.html`) are the app scaled by 0.77 (`wireframe px / 0.77`). The desktop page `wireframes-desktop.html` is drawn at the app's real size (1440 × 900), so its CSS values are app px as they are; `wireframes.html` only shows it scaled. Colors, ratios and texts are exact.
Theme tokens: the desktop mockup uses its own variable names; in the app use the theme tokens of `src/styles/tokens.css`: mockup `--acc` → `--t-acc`, `--acc-l` → `--t-acc-l`, `--acc-d` → `--t-acc`, the `--g1`/`--g2` gradient of the sign-in page → `linear-gradient(135deg, var(--t-fab), var(--t-acc))` (orange: #F26B3A → #B4431B), `--ink` → `--text`, `--mute` → `--muted`, `--line` → `--border`, `--exp` → `--expense`, `--inc` → `--income`. The mockup's six theme swatches are illustrative: use the app's themes (`components/themes.ts`, seven).
Rules behind every item: `docs/screen-registry.md` → "Baseline and planned changes" (the user's decisions with reasons). Read the entry an item names.
UI commits after P35 (invite code on sign-up, the early-access line and brand row, the amount formula on 5.4, creating a category from the desktop picker, the desktop new-row fixes) were UI-led and are synced into the wireframe (registry: "Synced from the UI on 09/11/2026"); they need no plan item.

## Order and dependencies
1. **P38**, **P39** and **P40** first (small, touch the existing 8.0 / 8.1 and the card; P37 builds on their form rules).
2. **P36** (the `/welcome` page and its shared marketing component).
3. **P37** (the sign-in / sign-up popup on `/welcome`; needs P36 for the buttons, P38 for the form rules).
Wireframe sources for P36–P37: `wireframes-desktop.html#/welcome` (live; `?dlg=auth&auth=up` and `?dlg=auth` open the popup; narrow the window below 820px for the phone layout), `wireframes.html` frames `#s8-4`, `#s8-4b`, `#s8-4c`, `#s8-4d`, `#d8-4`, `#d8-4b`, `#d8-4c`. Registry entry: "Welcome page `/welcome` (8.4…)".
Class mapping for the mockup CSS (`wireframes-desktop.html`) → the app (`src/styles/desktop.css`, `components.css`): `.mk`→`.au-mk`, `.mk-top`→`.au-top`, `.mk-hero`→`.au-hero`, `.mk-foot`→`.au-foot`, `.logo`→`.au-logo`, `.show`/`.lap`/`.phn`/`.fl`→`.au-show`/`.au-lap`/`.au-phn`/`.au-fl`, `.checks`→`.au-checks`, `.two`→`.au-two`, `.win`→`.au-win`, `.tgrid`/`.tt`→`.au-tgrid`/`.au-tt`, `.quotes`/`.bub`→`.au-quotes`/`.au-bub`, `.lgcard`→`.au-card`, `.lead`→`.au-lead`, `.grt`→`.au-grt`. New classes keep the `au-` prefix: `.au-cta`, `.au-nav`, `.au-end`, `.au-dlg`, `.au-x`.

## P38. Sign-up form: blank start, no saved-login autofill, tappable "?" tip · status: todo
- **Wireframe:** `#d8-1`, `#s8-1`, popup `#d8-4b`; registry "Welcome page" → rules "Autofill" and "Mã mời "?" tip".
- **Behavior:**
  - Sign-up (8.1 phone page, the desktop card in sign-up mode, the popup) starts with every field empty: the browser must not fill the saved username and password (user: it did on the phone).
  - In sign-in mode nothing changes (username filled from the account when known, `username` / `current-password` autofill).
  - The Mã mời "?" opens its tip on tap (second tap or a tap elsewhere closes it), on mouse hover and on keyboard focus; on a phone the "?" is 24px.
  - Switching the desktop card in place from sign-in to sign-up focuses the first EMPTY field (the username when it was cleared, else the repeat field); typed values are kept as today.
- **Changes:**
  1. `src/screens/S8_0_Auth/useAuthForm.ts`: the username starts as `mode === 'in' ? known : ''`; when `mode` changes to `up` and `username === known` (untouched prefill), clear it; when it changes back to `in` and `username === ''`, restore `known`. Any other typed value is kept.
  2. `src/screens/S8_0_Auth/desktop/SignCard.tsx`: username `autoComplete={up ? 'off' : 'username'}` (passwords already `new-password` / `current-password`); `toggle()` focuses the first empty field after 200ms instead of always the repeat field; drop `autoFocus` conflicts if the username is not the first empty field.
  3. `src/screens/S8_0_Auth/S8_1_SignUp.tsx`: check the same attributes (username `off`, both passwords `new-password`); the username must be empty on entry from 8.0 even when `known` is set.
  4. `src/screens/S8_0_Auth/InviteField.tsx`: `role="button"` (was `img`), an `open` state toggled by `onClick` (`e.preventDefault()` so a tap inside the label does not focus the input), closed by a `pointerdown` anywhere else and by Esc; class `open` on `.help-q`.
  5. `src/styles/components.css` (`.help-q`): show the tip for `.help-q.open`, `.help-q:focus-visible` and, inside `@media (hover: hover)`, `.help-q:hover` (a `:focus` rule alone never fires on iOS taps). Tip box: `position:absolute; left:-8px; bottom:calc(100% + 9px); width:min(230px, 64vw); padding:9px 11px; border-radius:10px; background:var(--text); color:#fff; font-weight:500; font-size:12px; line-height:1.4; text-align:left; box-shadow:0 10px 24px -8px rgba(15,23,42,.4); z-index:30; pointer-events:none`. Use the long-hand font properties (a shorthand with `inherit` is invalid and leaves the tip bold). Up to 820px wide: `.help-q { width:24px; height:24px; font-size:13px; margin-left:8px }`.
- **Remove:** the `:focus::after` opacity rule of `.help-q` (replaced by the three above).
- **Tests and docs:** e2e: on the phone sign-up page, with the account username known, the username input is empty; tapping the "?" shows the tip text (`inviteHelp`), tapping the page hides it. `CHANGELOG.md`: one bullet (use `daily-expense:write-changelog`).

## P39. Auth forms: more space between a label and its input · status: todo
- **Wireframe:** the sign-in / sign-up card `#d8-0`, `#d8-1`, `#d8-4b`, `#d8-4c` and the phone frames `#s8-0`, `#s8-0b`, `#s8-1`, `#s8-2b`, `#s8-4c`, `#s8-4d`; registry "Welcome page" → "Form spacing".
- **Behavior:** in the auth forms the label sat almost on its input (the Mã mời "?" even touched the input's top edge). The gap label → input is now 7px in the desktop card / popup, 8px at ≤ 820px wide (a phone-width window: the sheet), and about 8px (wireframe 6px ÷ 0.77) on the phone pages. The Mã mời label row is at least 24px high on a phone (the "?" is 24px) and 20px on desktop, so the "?" never touches the input.
- **Changes:**
  1. `src/styles/desktop.css`: `.au-card .field .lbl { display:block; margin-bottom:7px }`, `.au-card .field .lbl` containing the "?" gets `min-height:20px; display:flex; align-items:center`; in the 820px block `margin-bottom:8px` and `min-height:24px`.
  2. Phone pages 8.0, 8.1, 8.2 (forced): `.field .lbl { margin-bottom:8px }` inside `.bg-login` and `.welcome-field` (the phone `.field .lbl` is 2px today in `components.css`; do not change it for other screens).
- **Remove:** nothing.
- **Tests and docs:** none beyond a visual check at 375px and at 1440px (the "?" must not touch the input).

## P40. Theme tiles on the landing page: name only, compact · status: todo
- **Wireframe:** `#d8-0`, `#d8-4` (the Giao diện block), live `wireframes-desktop.html#/welcome` (click a tile); registry "Welcome page" → "Theme tiles".
- **Behavior:** each theme tile shows only the theme's name on its gradient (no "Còn lại" label, no amount: it meant nothing there). Tiles are 64px high (56px at ≤ 820px), name left-aligned, centred vertically, 13.5px / 700, one line. The chosen tile has the theme-coloured outline as today plus a white round check badge (24px, check icon 14px, `var(--t-acc)`) on its top-right corner (`top:-8px; right:-8px`, soft shadow); the badge fades and scales in (`opacity .2s`, `transform .3s`). Tiles have a faint top highlight (`inset 0 1px 0 rgba(255,255,255,.35)`), lift 3px on hover (no tilt). Still 3 columns on desktop and 2 at ≤ 820px; the grid is about 140px high instead of 220px.
- **Changes:**
  1. `src/screens/S8_0_Auth/desktop/AuthLanding.tsx` (or `LandingBody.tsx` after P36): the tile button contains `<span>{name}</span>` and `<i className="au-tk"><Icon name="check" size={14} /></i>`; delete the `<div><small>…</small><b>…</b></div>` block.
  2. `src/styles/desktop.css` `.au-tt`: `position:relative; padding:0 12px; min-height:64px; display:flex; align-items:center; box-shadow:0 10px 24px -12px rgba(15,23,42,.4), inset 0 1px 0 rgba(255,255,255,.35)`; `.au-tt:hover { transform:translateY(-3px) }`; `.au-tt span { font-weight:700; font-size:13.5px; white-space:nowrap }`; `.au-tk` as the badge above, shown only inside `.au-tt.on`; remove the old `small` / `b` rules. In the 820px block `.au-tt { min-height:56px; padding:0 12px }` (replaces the 88px tiles of P36).
- **Remove:** i18n key `landing.themes.left` ("Còn lại") in `auth.json`; the `SAMPLE.left` field stays (the hero chip uses it).
- **Tests and docs:** `e2e/desktop.spec.ts` clicks `.au-tt` nth(3): keep it passing (the tile is still a button of that class). `CHANGELOG.md`: fold into the landing-page bullet.

## P36. Welcome page `/welcome` · status: todo
- **Wireframe:** `#d8-4` (desktop), `#s8-4` / `#s8-4b` (phone), live `wireframes-desktop.html#/welcome`; registry "Welcome page `/welcome` (8.4…)", rules "Rules", "Responsive", "Phone text balance", "Button effects", "Content".
- **Behavior:**
  - A page for new visitors (shared links, posts), reachable without an account at `#/welcome`; ONE responsive page, no separate phone version: the layout follows the window width (breakpoint 820px), not the desktop/phone layout switch of `useLayout`.
  - Always in the orange theme; the theme tiles recolour it for the visit only, as on 8.0 desktop.
  - The same marketing sections as the desktop sign-in page (hero, Lý do bạn chọn, Ghi sổ, Giao diện, Tiết kiệm, user comments, footer), from one shared component, so the copy cannot drift. `/` and `/signup` on desktop keep the card and use the same component.
  - The main button is **Tham gia truy cập sớm** (early access); it opens the sign-up form in a popup (P37). A small link **Đăng nhập** opens the sign-in form in the same popup. Neither goes to `/` or `/signup`.
  - Button places: a sticky top bar (logo, name, "Phiên bản truy cập sớm" on the left; on the right the link Đăng nhập and the small button), under the lead (button, then "Đã có tài khoản? Đăng nhập"), and a closing block before the footer with only the button and the same "Đã có tài khoản? Đăng nhập" line (no heading, no text).
  - A visitor who is already signed in is redirected to the app (`#/` ) like every unknown path (see "Open for the user").
  - Button effects (all three buttons): a light sheen sweeps across every 2.4s (already running when the page opens: `animation-delay:-.7s`), a ring pulses out every 1.8s, hover lifts 3px and scales 1.035 with a stronger glow and pauses the pulse, press scales .97; none of it with `prefers-reduced-motion`. No arrow in the button.
  - Phone layout (≤ 820px), all from the block "/welcome on a phone-width window" at the end of the mockup's `.mk` rules: one column, 18px side padding, gap 54px; the sticky bar shows only the small button (the link leaves the bar); the headline is 28px / line-height 1.12 with `text-wrap:balance` and "tiện lợi" never alone on a line (`white-space:nowrap` on the accent span); h2 24px balanced; lead 15.5px; the two buttons under the lead and in the closing block are full width (padding 14px 20px) with the link under them; the laptop is not rendered (so its iframe is not loaded) and the phone mockup stands centred in the flow with the two chips at its sides (left 0 / top 14%, right 0 / bottom 7%; chip padding 7px 11px, font 11px); the four reasons are a grid of rows of EQUAL height (`display:grid; grid-auto-rows:1fr; gap:8px; width:100%`; each row `display:flex; border-radius:16px; font-size:13.5px; line-height:1.3; padding:6px 14px 6px 8px; min-height:50px`; text `text-wrap:balance`; the first reason is not larger, only its gradient text); Ghi sổ / Giao diện / Tiết kiệm stack, text first, picture below (the Ghi sổ picture after its text), windows flat (no tilt); theme tiles 2 per row (56px high, see P40); the comment fills the width (bubble 14.5px, padding 20px 18px 18px). No sideways scroll from 360px up.
  - The sticky bar and the closing block text have no new i18n besides the keys below.
- **Changes:**
  1. `src/screens/S8_0_Auth/desktop/AuthLanding.tsx`: move the marketing column (`.au-mk`, everything but `<SignCard>`) into a new `LandingBody` (same folder) with props `theme`, `setTheme` and an optional `welcome?: { onJoin: () => void; onSignIn: () => void }`. Without `welcome` it renders exactly as now. With it: `.au-mk` gets class `wide` (no `margin-right`), the top bar gets the nav, the hero gets the button row, and the closing block is added before `.au-foot`. `AuthLanding` becomes `<LandingBody …/> + <SignCard …/>`.
  2. New `src/screens/S8_0_Auth/S8_4_Welcome.tsx`: holds the theme state (same `applyTheme` / restore-to-peach effect as `AuthLanding`), renders `LandingBody` with `welcome` handlers and the dialog of P37.
  3. `src/App.tsx` `AuthRoutes`: `/welcome` → `<S8_4_Welcome />` in both branches (the desktop branch returns it before the `/` / `/signup` check; the phone branch gets `<Route path="/welcome" …>`). Only signed-out / expired sessions reach it: `Gate` already sends signed-in users to `AnimatedRoutes`, whose `*` route redirects to `/`; `must-change` keeps the forced page.
  4. Width: the phone `.app` is limited to `--col` (430px) and `.desk .app > .bgpage` to 460px. While `/welcome` is shown, toggle a class on `<html>` (like `desk` in `Gate`) and add `.welcome-page .app { max-width: none }` so the page uses the full window at any width.
  5. Styles in `src/styles/desktop.css` (port from the mockup with the class and token mapping above): `.au-mk.wide`, the sticky `.au-top` (`position:sticky; top:0; z-index:4; margin:-34px -56px 0; padding:14px 56px; background:color-mix(in srgb, var(--bg) 78%, transparent); backdrop-filter:blur(14px)`), `.au-nav` (`margin-left:auto; display:flex; align-items:center; gap:20px; font-size:14px`; link: `var(--t-acc)`, 700, underline on hover), `.au-cta` (+ `.sm`, + the keyframes `au-sheen` and `au-ring`, `@media (prefers-reduced-motion: reduce)`), `.au-cta-row`, `.au-end` (`padding:44px 0 10px; gap:18px`), and the whole `@media (max-width: 820px)` block (keyframes included). Put the block AFTER the base rules it overrides (the mockup had a bug where an earlier media rule lost to a later base rule).
  6. i18n `src/i18n/locales/vi/auth.json`, add under `landing`: `welcome.join` "Tham gia truy cập sớm", no keys for the closing block (button and link only); change the existing `landing.themes.lead` from "Bảy bộ màu, đổi trong một chạm. Cả ứng dụng đổi theo, từ thẻ tổng đến thanh cuộn." to "Dễ dàng thay đổi màu sắc theo sở thích" (this also changes the desktop sign-in page, same component); reuse `card.hasAccount` ("Đã có tài khoản?") and `signIn.submit` ("Đăng nhập"). When early access ends only `welcome.join` changes (to "Tạo tài khoản").
  7. Scrollbar: in the app the document scrolls, so check at 375px that the strip at the scrollbar has the same background as the page (`html, body` background = `var(--bg)`; if the gradient sits on an inner block, move it to the scrolling element).
  8. Do not load the preview iframes of blocks that are not in view on a phone more than today (`loading="lazy"` already); the laptop `Devices` part is not mounted at ≤ 820px (use a `matchMedia('(max-width: 820px)')` hook).
- **Remove:** nothing (`AuthLanding` keeps its behaviour).
- **Tests and docs:**
  - `e2e/welcome.spec.ts` (new): at 375 × 812, `#/welcome` has no horizontal scroll, the four reason rows have the same height, the sticky bar button is visible after scrolling.
  - `e2e/desktop.spec.ts` stays green (the landing page is unchanged).
  - `docs/screens.md`: row **8.4. | Welcome | Giới thiệu | Page | `#/welcome`, only when not signed in (signed-in users go to the app); always in the orange theme | `S8_0_Auth/S8_4_Welcome.tsx`, `S8_0_Auth/desktop/LandingBody.tsx`**; the desktop-layout paragraph gets one sentence.
  - `CHANGELOG.md`: one bullet under the newest block (use `daily-expense:write-changelog`).

## P37. Sign-in / sign-up popup on `/welcome` · status: todo
- **Wireframe:** `#d8-4b` (sign-up), `#d8-4c` (sign-in), `#s8-4c` (phone sign-up sheet), `#s8-4d` (phone sign-in sheet); registry "Welcome page" → "Popup".
- **Behavior:**
  - Tham gia truy cập sớm opens the form as **sign-up**, Đăng nhập as **sign-in**, both over `/welcome`, so a visitor never has to go to `/`. The form is the same one as the desktop card (title, fields, Mã mời, buttons, errors, invite error); the link at the bottom (Tạo tài khoản mới / Đăng nhập) switches the popup in place and keeps the typed values.
  - Wide window (> 820px): a centred card (380px) over a dimmed, blurred page; ✕ at its top right. Phone width (≤ 820px): a bottom sheet (full width, rounded top, slides up, up to 92% of the height, safe-area padding).
  - Backdrop: a light theme tint with a soft blur, NEVER dark (user: too much contrast).
  - Closes with ✕, a tap or click on the backdrop, Esc, and the phone back button; the page behind keeps its scroll.
  - Success opens the app: sign-in swaps in the app (the session changes, `Gate`), sign-up navigates to `/` as 8.1 does today; the welcome page is not revisited. Sign-out still lands on `/` (8.0): the plain form on a phone, the landing page with the card on desktop.
  - Enter submits; on open the username is focused; errors and the "session expired" notice behave as on 8.0.
  - Sign-up rules, empty start and the "?" tip: P38.
- **Changes:**
  1. `src/screens/S8_0_Auth/desktop/SignCard.tsx`: add `variant?: 'float' | 'dialog'` and `onClose?`. With `dialog`: class `au-card inpop`, a ✕ button (`.au-x`, `aria-label` = `common:close`) as the first child; everything else unchanged (same `useAuthForm`).
  2. New `src/screens/S8_0_Auth/AuthDialog.tsx`: backdrop `.au-dlg` + `<SignCard variant="dialog" …/>`; `role="dialog"`, `aria-modal`, focus moves into it and returns to the button that opened it, Esc and backdrop click close it (reuse `useEscClose` from `components/Popover.tsx`).
  3. Open state in the URL so the back button closes it and a reload keeps it: `#/welcome?auth=in` / `#/welcome?auth=up` (`useSearchParams` in `S8_4_Welcome.tsx`). Opening pushes the entry; switching inside the dialog uses `replace`; closing uses `nav(-1)` when the entry was pushed by the page, else `replace` to `/welcome`.
  4. `S8_4_Welcome.tsx`: `onJoin` → `?auth=up`, `onSignIn` → `?auth=in`; render `<AuthDialog>` when the param is set. The page behind must not scroll while the dialog is open (`overflow:hidden` on `<html>`, restored on close).
  5. `src/styles/desktop.css`: `.au-dlg { position:fixed; inset:0; z-index:20; display:grid; place-items:center; background:color-mix(in srgb, var(--t-acc-l) 62%, rgba(255,255,255,.5)); backdrop-filter:blur(7px); animation:fade .2s }`; `.au-dlg .au-card { position:relative; right:auto; top:auto; transform:none; animation:pop2 .22s var(--ease-out) }` (use the app's existing fade / pop keyframes or add equivalents); `.au-x { position:absolute; right:14px; top:14px; width:30px; height:30px; border-radius:50%; color:var(--muted); font-size:15px }`, hover `background:var(--t-acc-l); color:var(--t-acc)`. In the 820px block (after the base rules): `.au-dlg { place-items:end center }`, `.au-dlg .au-card { width:100%; max-width:none; border-radius:24px 24px 0 0; max-height:92dvh; padding:22px 20px calc(22px + env(safe-area-inset-bottom)); animation:au-sheetup .28s var(--ease-out) }`, `@keyframes au-sheetup { from { transform:translateY(60px); opacity:0 } }`. The `.au-card` base rules must not win over these (raise the specificity as the mockup does with `body`).
  6. No new texts: the popup reuses `signUp.title`, `card.welcome`, `card.noAccount`, `card.hasAccount`, `card.toSignUp`, `signIn.submit`, `signUp.submit`, `common:close`.
- **Remove:** nothing.
- **Tests and docs:**
  - e2e (`e2e/welcome.spec.ts`): the top button opens sign-up (title "Tạo tài khoản", Mã mời visible); Đăng nhập opens sign-in ("Chào mừng trở lại"); the switch link changes the title in place; Esc and ✕ close; the browser back closes it; signing in from the popup lands in the app. At 375px the card sits at the bottom (`bottom` = viewport height).
  - `docs/screens.md`: mention the popup in the 8.4 row; `CHANGELOG.md`: fold into the P36 bullet.

## Decided for the welcome page
Confirmed by the user, 09/11/2026:
- A signed-in visitor opening `#/welcome` is redirected into the app (nothing to build; no "Mở ứng dụng" button).
- The closing block is only the button and the "Đã có tài khoản? Đăng nhập" line: no heading, no lead text, no invite-code hint.
- The popup state lives in the URL (`?auth=in|up`), so the phone back button closes it and a campaign link can open it.
Still open: the phone Giao diện (theme tiles) and Tiết kiệm blocks are built from the desktop ones (stacked); they are not drawn in the static frame `#s8-4b`.

## Open for the user
Decisions made while building the desktop layout, to confirm or reverse:
- 4.0 has no "Đóng kỳ" row action (a period is closed only by creating the next one, 4.3).
- On the Thu nhập sheet the Loại of an existing row cannot change; savings rows have no description; "Không nguồn gốc" in a new row clears and greys the description (R3.1); incomes accept a minus sign (D60).
- Thống kê keeps the app's ring with its legend; the frame `#d5-3` still draws bars with %: redraw the frame as the ring.
- The 6.0 jump list was not checked visually against the frame; 7.0 / 6.0 keep the phone's top blocks (the frame's three KPI cards on 7.0 are not built).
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
