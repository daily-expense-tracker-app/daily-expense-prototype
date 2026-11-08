# UI change plan

Based on: UI commit `c13cb51` (daily-expense-ui) · wireframe commit: the one recorded in `daily-expense-ui/docs/wireframe-sync.md` (daily-expense-prototype) · 2026-11-08
How to use: implement the items in the suggested order; each is independent unless it names a dependency. When an item is done, tell the user, so the next run of the skill marks it implemented and removes it from the wireframe's planned list.
Sizes: phone frames (`wireframes.html`) are the app scaled by 0.77 (`wireframe px / 0.77`). The desktop page `wireframes-desktop.html` is drawn at the app's real size (1440 × 900), so its CSS values are app px as they are; `wireframes.html` only shows it scaled. Colors, ratios and texts are exact.
Theme tokens: the desktop mockup uses its own variable names; in the app use the theme tokens of `src/styles/tokens.css`: mockup `--acc` → `--t-acc`, `--acc-l` → `--t-acc-l`, `--acc-d` → `--t-acc`, the `--g1`/`--g2` gradient of the sign-in page → `linear-gradient(135deg, var(--t-fab), var(--t-acc))` (orange: #F26B3A → #B4431B), `--ink` → `--text`, `--mute` → `--muted`, `--line` → `--border`, `--exp` → `--expense`, `--inc` → `--income`. The mockup's six theme swatches are illustrative: use the app's themes (`components/themes.ts`, seven).
Rules behind every item: `docs/screen-registry.md` → "Baseline and planned changes" (the user's decisions with reasons). Read the entry an item names.
UI commit `f362fd4` (sidebar sign-out dialog portalled) came after the last sync; the wireframe already draws that dialog over the whole window, so no sync was needed.

## Order and dependencies
1. P32 (sign-in theme): small, independent.
2. P33 (desktop sign-in landing page): the page, the card and the static sections.
3. P34 (live previews with the looping demo): needs P33.
4. P35 (user comments from `docs/user-comments/`): needs P33; can go before P34.
The phone layout must not change except P32: desktop rules stay behind `useLayout() === 'desktop'` or in `src/styles/desktop.css` under `.desk`.

## P32. Sign-in screens always in orange; the user's theme after signing in · status: todo
- **Wireframe:** phone `#s8-0`, `#s8-0b`, `#s8-1`, `#s8-2b`; desktop `#d8-0`, `#d8-1`. Registry: "Sign-in screens in orange on the phone too" and, in "Desktop sign-in as a landing page", the "Sign-in theme" rule.
- **Behavior:** 8.0, 8.1 and the forced 8.2 always use the orange theme (Đào & đất nung, `peach`), whatever the account's theme is; after Đăng xuất the app goes back to orange. Once signed in (data loaded) the account's own theme applies, as today. On the phone the top block behind the logo and the main button are orange gradients (the peach theme's own main-button colour, dark brown, is NOT used here: user decision).
- **Changes:**
  1. `src/App.tsx` `Gate`: the theme passed to `applyTheme` becomes the account's theme when signed in with data, else `'peach'` (today: `null`, which leaves Xanh ngọc). Update the comment ("the 8.x pages use Đào & đất nung").
  2. `src/styles/components.css` `.welcome-top`: replace the fixed teal→purple gradient with `linear-gradient(160deg, #FDBA74, #F26B3A 50%, #B4431B)`. It is only used on 8.0 / 8.2, so no theme condition is needed.
  3. Main button on these pages (`.bg-login .btn.pri`): `background: linear-gradient(135deg, #F26B3A, #B4431B); box-shadow: 0 6px 14px #f26b3a44;` (the other buttons keep the theme tokens, which are now peach).
  4. The desktop split-screen hero (`AuthHero`) is replaced by P33; if P32 ships first, it simply turns orange with the same rule.
- **Tests and docs:** a unit or e2e check that the signed-out `<html>` carries `theme-peach` and a signed-in account its own theme (`e2e/accounts.spec.ts` signs in and out already). `docs/screens.md` 8.0 row: "always in the orange theme". `CHANGELOG.md`.

## P33. Desktop sign-in: a landing page with a floating sign-in card · status: todo
- **Wireframe:** `#d8-0` (sign in), `#d8-1` (sign up) = `wireframes-desktop.html#/login` and `#/login?auth=up`; code in `wireframes-desktop.html`: `loginPage()`, `setAuth()`, `mountLogin()` and the CSS block under `/* 8.0 sign in */` (classes `.auth .mk .mk-top .mk-hero .checks .two .tgrid .tt .stats .win .quotes .bub .who .av2 .lgcard .lg-more .or .alt .rv`). Registry: "Desktop sign-in as a landing page" (every rule below with the user's reasons).
- **Behavior:**
  - Desktop only (phone 8.0 / 8.1 unchanged apart from P32). One page for `#/` and `#/signup`: the left part scrolls, the sign-in card floats on the right, fixed and vertically centred, and stays put while the left scrolls.
  - **Card:** logo; title "Chào mừng trở lại"; Tên đăng nhập; Mật khẩu; main button Đăng nhập; a divider line with "Chưa có tài khoản?"; below it the button "Tạo tài khoản mới". "Tạo tài khoản mới" switches the card to sign-up in place: the title becomes "Tạo tài khoản", "Ít nhất 8 ký tự" (muted, 12px) and the field Nhập lại mật khẩu slide open under Mật khẩu (0.35s) and the new field gets the focus, the main button reads "Tạo tài khoản", the divider "Đã có tài khoản?" and the lower button "Đăng nhập", which folds the extra field away again. Typed values are kept when switching. The URL follows the mode (`#/` ↔ `#/signup`, replace) but the page must NOT remount: the previews (P34) must not reload. Validation, errors, busy state and submit are the existing ones of 8.0 / 8.1 (the "Ít nhất 8 ký tự" line turns into the existing error after the first press, as today). The expired notice of 8.0 shows above the fields as today. No Đăng nhập / Tạo tài khoản tab switch on top any more.
  - **Left side, top to bottom** (texts exact, from the user):
    1. App row: logo (38px) + "Sổ chi tiêu", under the name "Phiên bản truy cập sớm" (11.5px, 600, `--t-acc`).
    2. Hero: headline "Giải pháp ghi sổ chi tiêu **tiện lợi**" on ONE line ("tiện lợi" as gradient text; font `clamp(26px, 2.9vw, 46px)`, `white-space: nowrap`, letter-spacing −.025em), starting about 38px under the app row; lead (17px, muted, max 540px): "Chia kỳ chi tiêu, tạo danh mục, đặt mục tiêu tài chính, quản lý quỹ tiết kiệm,... Hỗ trợ phiên bản dành cho máy tính và di động."; then the devices (P34; until then leave the space for them).
    3. Section "Lý do bạn chọn" (eyebrow "Sổ chi tiêu"; "bạn chọn" gradient): four pills stacked one per line, longest first: "Tham gia cộng đồng phát triển liên tục cải thiện" (the highlight: 16.5px, 800, gradient text that slowly shines across in a 5s loop, pill tinted `--t-acc-l` with a theme border), "Quản lý quỹ tiền của bạn một cách thông minh và hiện đại", "Phù hợp cho giới trẻ, sinh viên và người đi làm", "An toàn dữ liệu, mã hóa đầu cuối". Pill: white .72, 1px `--border`, radius 99px, padding 6px 16px 6px 6px, 14.5px 600, a 22px round gradient ✓ on the left; each pill on one line from 1024px up.
    4. Section "Ghi sổ" / "Kiểm soát **gia tốc tiêu dùng**": the Thống kê preview (P34) on the left, on the right the lead "Lịch chi tiêu, biểu đồ từng ngày và tỷ trọng mỗi danh mục: thấy ngay ngày nào tiêu mạnh tay để kịp phanh lại." and two figure rows from the preview's data: "Trung bình mỗi ngày" (sum of the days so far ÷ number of days; sample 365) and "Ngày chi nhiều nhất, <dd/mm>" (sample 15/10, −900, in `--expense`).
    5. Section "Giao diện" / "Cá nhân hóa **theo ý muốn**", lead "Bảy bộ màu, đổi trong một chạm. Cả ứng dụng đổi theo, từ thẻ tổng đến thanh cuộn." (the mockup says six; the app has seven): one tile per app theme (gradient of the theme, its name from `settings.theme.names.<id>`, "Còn lại" + the sample's 10.100). A click recolours the whole sign-in page, the card and the previews at once (apply the theme class to `<html>` while on the page); the clicked tile gets a 3px ring. Not saved, and gone after signing in (the account's theme applies).
    6. Section "Tiết kiệm" / "Nhìn quỹ của bạn **lớn dần**", lead "Gửi vào ngay trong kỳ, rút ra khi cần. Tổng tài sản luôn được cộng sẵn.": three figure rows (Tổng tài sản 16.500, Quỹ tiết kiệm 6.000, Gửi vào tháng 10 +3.000, from the sample data) beside the savings preview (P34).
    7. Section "Trải nghiệm người dùng" / "Cùng xem trải nghiệm của các bạn nhé": the user comments (P35; until then leave it out).
    8. Footer line "© 2026 Sổ chi tiêu" (muted 12px, top border).
  - **Look:** page background: two soft radial tints of the theme over `--bg` (see `.auth`); left column padding 34px 56px 40px, right margin `min(470px, 40vw)` so it never runs under the card; 110px between sections; section titles 32px 800 −.02em with a 12px uppercase eyebrow in `--t-acc`. Card: 380px wide, right `clamp(24px, 4vw, 64px)`, radius 24px, padding 28px 28px 24px, white .84 with `backdrop-filter: blur(18px) saturate(1.4)`, a theme-tinted shadow (`.lgcard`), fades in on load.
  - **Motion:** each section fades and rises 24px into view once (0.7s) when scrolled to (the hero is visible at once); hover: figure rows slide 6px right with a theme border and their icon tilts; ✓ icons tilt and grow; a pill slides 6px right with a theme border; theme tiles lift 4px and tilt −1deg. Nothing moves under `prefers-reduced-motion: reduce`.
- **Changes:**
  1. New `src/screens/S8_0_Auth/desktop/AuthLanding.tsx` (the page) and `SignCard.tsx` (the card with both modes, using the submit logic of `S8_0_SignIn` / `S8_1_SignUp`; move that logic into a shared hook so phone and desktop use the same code).
  2. `src/App.tsx` `AuthRoutes`: on desktop render `AuthLanding` for both `/` and `/signup` outside the `key={loc.pathname}` wrapper (the key remounts the page on every path change); the phone keeps today's routes.
  3. Remove `AuthHero` and `AuthSwitch` (`AuthDesk.tsx`) and their CSS (`.welcome-hero`, `.auth-seg`, the `.desk .welcome*` split-screen rules in `desktop.css`).
  4. New CSS in `src/styles/desktop.css` (scoped to the landing page; port the mockup values above).
  5. i18n `src/i18n/locales/vi/auth.json`: add `landing.earlyAccess` "Phiên bản truy cập sớm", `landing.title` / `landing.titleAccent` ("Giải pháp ghi sổ chi tiêu" / "tiện lợi"), `landing.lead`, `landing.reasons.title` "Lý do bạn chọn" (+ eyebrow), `landing.reasons.items` (the four texts, in display order), `landing.log.*`, `landing.themes.*`, `landing.savings.*`, `landing.comments.*` (eyebrows, titles with their gradient parts, leads, figure labels), `landing.footer`; `card.welcome` "Chào mừng trở lại", `card.noAccount` "Chưa có tài khoản?", `card.hasAccount` "Đã có tài khoản?", `card.toSignUp` "Tạo tài khoản mới", `card.passwordHint` "Ít nhất {{min}} ký tự". Remove `hero` and `switch.*`.
  6. This page is the user's own marketing page: its headlines and leads are wanted on screen (an exception to the "no explanatory text" rule, user decision).
- **Remove:** `AuthHero`, `AuthSwitch`, `auth.json` `hero` and `switch.*`, the split-screen CSS.
- **Tests and docs:** `e2e/desktop.spec.ts` step "8.0 split screen → 8.1": now Tạo tài khoản mới opens the repeat field in place, then sign up; add: the URL becomes `#/signup` and the card switches back with Đăng nhập. `docs/screens.md`: 8.0 / 8.1 rows and the "Desktop layout" paragraph (8.0 is a landing page with a floating card, no longer a split screen). `CHANGELOG.md`.

## P34. Live previews on the sign-in page, with a looping demo · status: todo
- **Wireframe:** `#d8-0` hero and the Ghi sổ / Tiết kiệm sections; code: `phoneMock()`, `shot()`, `fitShots()`, `DEMO` and `runDemo()` and the CSS `.show .lap .scr .base .phn .ph-* .fl .win .wtop #dcur`. Registry: "Previews are the app itself", "Looping demo in the previews", "Device look", "Motion".
- **Behavior:**
  - **Hero devices:** a silver laptop showing the desktop 5.0 Chi tiêu of the sample period, and, overlapping its right side, a phone (214 × 440, tilted 5°) showing the phone 5.1 of the same period (Còn lại 10.100, Thu +20.000, Chi −9.500, the four latest days). Two floating chips over them, bobbing slowly (6s): "Còn lại kỳ này 10.100" and "Hôm nay, 26/10 −162". At 1440 × 900 both devices end inside the first screen (phone bottom about 796px).
  - **Device look (user):** mid-tone brushed silver, not black: gradient `linear-gradient(145deg, #d6dae0, #98a0ab 32%, #c3c8cf 52%, #7b8491 78%, #aeb5bf)` with a 1px #646c78 edge. Laptop: lid with a silver bezel on all four sides (15px 12px 14px) and a 6px webcam lens centred in the top bezel; under it a 2px dark hinge (#4b525d) and a 13px deck exactly as wide as the lid (no overhang), rounded at its bottom corners, with a small thumb notch. Phone: 7px silver frame, a dark pill cut-out at the top with a front camera lens. The laptop starts at the column's text edge.
  - **Windows:** Ghi sổ shows the desktop Thống kê tab in a browser window (three grey dots, tilted `rotateY(9deg) rotateX(3deg)`, cropped to 1440 × 650); Tiết kiệm shows 7.0 (tilted the other way, cropped to 1440 × 540). Hover straightens a window, lifts it 6px and grows it 2%; hovering the hero lifts the laptop and straightens and raises the phone.
  - **Looping demo (user):** in each desktop preview a large pointer glides between targets, hovers them (rows light up as on real hover) and clicks with a small theme-coloured ripple, forever. Laptop: three sheet rows → Thu nhập → Thống kê → sweep along the day graph (its crosshair and tooltip follow) → a calendar day → Mục tiêu → Chi tiêu (about 25s a round). Thống kê window: sweep the graph, three calendar days, sweep again. Savings window: the three transfer rows, then the cards. It never adds, edits or opens anything. Phone: the whole page under the status bar (title, Còn lại card, tabs, list) scrolls up 190px and back every 11s, as in the app (the card moves with the list and slides under the fixed status bar), and a tap ripple lands on a row once a round.
  - Previews follow the theme tiles (P33). Nothing animates under `prefers-reduced-motion: reduce`.
- **Changes (user decision: real components, not videos):**
  1. A preview mode of the app itself, isolated from the signed-in store: e.g. `#/preview/period`, `#/preview/stats`, `#/preview/savings` rendered in a same-origin `<iframe>` (as the mockup does) that boots the store from the fictional sample (`daily-expense-prototype/docs/sample-data.md`; seed `docs/seed-data.json`, migrate to the current schema or add a v5 fixture to `src/data/__fixtures__`) with a saver that never sends anything, the desktop layout forced at 1440 × 900, no session, no network. The iframe is scaled with `transform: scale(width / 1440)` and `pointer-events: none`, `tabindex=-1`, `aria-hidden`.
  2. The preview reads the theme from its URL (`?theme=<id>`); P33's tiles update the iframes' URL hash so they recolour without reloading.
  3. The demo script runs only in preview mode: it dispatches real `mousemove` / `click` events at the targets above (so the graph tooltip and tab switches are the app's own) and sets a stand-in hover class on rows and days. Port `DEMO` / `runDemo()` from the mockup.
  4. The phone in the hero is a small static rendering of 5.1 (the mockup's `phoneMock()`), or the phone layout of the same preview mode at 390px; either way the whole page scrolls as described.
  5. Device frames, chips, hover motion: CSS in `desktop.css`, values above.
- **Tests and docs:** a unit test that preview mode never calls the saver or the network; e2e: the sign-in page shows three preview frames and stays usable while they run. `docs/screens.md`: a line for the preview mode (not a screen). `CHANGELOG.md`.

## P35. User comments from `docs/user-comments/` · status: todo
- **Wireframe:** `#d8-0`, section "Trải nghiệm người dùng"; code: `QUOTES` and the `.quotes .qt .bub .who .av2` CSS. Registry: "User comments as editable content" and item (5) of "Desktop sign-in as a landing page".
- **Behavior:** each comment is a speech bubble (white, radius 18px, five amber stars, a large faint “ in the corner, a tail towards the photo) with, under it, a round photo and beside it the full name (bold) and the profession (muted). One comment: one wider bubble (up to 640px, 16px text, 58px photo). Several: three across (42px photos, the middle one 34px lower). Hover lifts a bubble 8px and turns the photo slightly. With no comments the section is not shown. If a photo is missing, the initial of the last word of the name shows on a theme gradient.
- **Changes (user decision: bundled at build time):**
  1. New folder `daily-expense-ui/docs/user-comments/`: one JSON file per comment (`{ "name", "profession", "text", "photo" }`, `photo` = a file name in the same folder) plus the photos; the display order is the file-name order. A short `README.md` there says how to add or change one.
  2. First entry, from the user: photo `nhph.jpg` (1020 × 1020; copy from `daily-expense-prototype/temp/user-comments/nhph.jpg`, which is outside git, or ask the user), name, profession and text exactly as in `QUOTES` of `wireframes-desktop.html`.
  3. Load them with `import.meta.glob('../../docs/user-comments/*.json', { eager: true })` and the photos with `import.meta.glob(... { query: '?url' })` in the landing page; validate each entry (zod, like the data schema) and skip a broken one rather than break the page.
  4. Render the section in `AuthLanding.tsx` (P33).
- **Tests and docs:** a unit test that every file in `docs/user-comments/` passes the validation. `CHANGELOG.md`.

## Open for the user
Decisions made while building the desktop layout, to confirm or reverse:
- 4.0 has no "Đóng kỳ" row action (a period is closed only by creating the next one, 4.3).
- On the Thu nhập sheet the Loại of an existing row cannot change; savings rows have no description; "Không nguồn gốc" in a new row clears and greys the description (R3.1); incomes accept a minus sign (D60).
- Thống kê keeps the app's ring with its legend; the frame `#d5-3` still draws bars with %: redraw the frame as the ring.
- The 6.0 jump list was not checked visually against the frame; 7.0 / 6.0 keep the phone's top blocks (the frame's three KPI cards on 7.0 are not built). (8.0 / 8.1 are replaced by P33.)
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
- P31 desktop parts: 8.0 / 8.1 switch and split screen `6aedd26`; 7.0 transfers table, Số dư ban đầu in place `f8ace8f`; 6.0 jump list, in-place values and Email, theme grid, file drop `7f323ea`; Mục tiêu target in place `6e73639`; Thống kê hover crosshair `4c190c4`; new-account sidebar fix `c80d865`, `0d3c300`
