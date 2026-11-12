# Sample data (fictional)

Used in the wireframes and as the **demo seed** for the prototype. It is entirely made up: never use names or figures from `references/personal-fund.xlsx`. Keep the numbers consistent when screens change.

## Settings (6.0)
- Expected Sinh hoạt maximum: 4.000 · large expenses highlighted from 200 (so 318 and 250 are red on 5.1) · amounts always in nghìn đồng

## Periods (4.0)
| Name | Start → end | Thu | Chi | Entries |
|---|---|---|---|---|
| Tháng 10/2026 | 01/10/2026 → (none) | +10.500 (carry-over from Tháng 9) | −245 | 4 |
| Tháng 9/2026 | 01/09/2026 → 30/09/2026 | +20.000 | −9.500 | 43 (40 expenses + 2 incomes + 1 savings deposit) |
| Du lịch Đà Lạt | 14/08/2026 → 18/08/2026 | +2.000 (savings withdrawal) | −3.200 | 18 |
| Kỳ lương 5/7 – 4/8 | 05/07/2026 → 04/08/2026 | +19.000 (incl. a 4.000 savings deposit) | −8.900 | 38 |

Creating "Tháng 11/2026" (start 01/11/2026) with "Tháng 10/2026" selected carries over **+10.255** (10.500 − 245).

## Tháng 9/2026 in detail (the period shown on 5.x)
- **Summary card:** Thu 20.000 · Chi 9.500 · Số dư 10.500 · reserve 400 (hidden) · **Còn lại 10.100**.
- **Sinh hoạt:** maximum 4.000 · spent 3.100 = 2.850 categorized (36 entries) + 250 untracked (4 entries) · remaining 900.
- **Goals** (targets 6.800, spent 6.400). Gia đình is marked done; the reserve over the other goals is still 4.800 − 4.400 = 400:

| Goal | Icon | Target | Spent | Bar |
|---|---|---|---|---|
| Nhà ở | 🏠 | 2.500 | 2.600 | red (over) |
| Gia đình | 👨‍👩‍👧 | 2.000 | 2.000 | green (met), **done** (D59) |
| Mua sắm | 🛍️ | 1.000 | 900 | yellow |
| Đi lại | 🛵 | 700 | 582 | yellow |
| Sức khỏe | 💊 | 600 | 318 (3 entries) | yellow |

- **Expenses shown on 5.1** (newest day first):
  - Thứ 4 · 30/09: Ăn trưa 60 (Sinh hoạt) · untracked 16 · Đổ xăng 51 (Đi lại) · Cà phê 35 (Sinh hoạt)
  - Thứ 3 · 29/09: Khám bệnh 318 (Sức khỏe) · Áo khoác 250 (Mua sắm)
  - Thứ 2 · 28/09: Đi chợ 92 (Sinh hoạt) · Tiền điện 646 (Nhà ở) · Biếu ba mẹ 500 (Gia đình)
- **5.3 chart 1 calendar** (Tháng 10/2026, daily Chi, sums to 9.500; 27–31/10 empty): 1: 280, 2: 310, 3: 520, 4: 420, 5: 230, 6: 190, 7: 260, 8: 350, 9: 300, 10: 560, 11: 400, 12: 240, 13: 210, 14: 330, 15: 900, 16: 290, 17: 480, 18: 450, 19: 220, 20: 180, 21: 340, 22: 270, 23: 310, 24: 730, 25: 568, 26: 162. Busiest day 15/10 (900), weekends a bit higher. Days from 200 (the "Tô màu khoản chi lớn từ" value) are red in the all-spending calendar; in the Chỉ tính sinh hoạt view (max 160) none is red. 5.1 shows 25/10 and 26/10 of this list.
- **5.3 chart 1, Chỉ tính sinh hoạt on** (living only, sums to 3.100; 26/10 = 60 + 16 + 35 = 111, 25/10 has none): 1: 140, 2: 150, 3: 150, 4: 140, 5: 110, 6: 95, 7: 120, 8: 130, 9: 105, 10: 160, 11: 150, 12: 90, 13: 100, 14: 135, 15: 130, 16: 110, 17: 150, 18: 140, 19: 100, 20: 85, 21: 125, 22: 105, 23: 115, 24: 154, 26: 111.
- **5.3 chart 2 "Mục tiêu"** (share of Chi 9.500): Sinh hoạt 2.850 (30,0%) · Không nguồn gốc 250 (2,6%) · Nhà ở 2.600 (27,4%) · Gia đình 2.000 (21,1%) · Mua sắm 900 (9,5%) · Đi lại 582 (6,1%) · Sức khỏe 318 (3,3%).
- **Incomes:** Thứ 3 · 01/09 "Còn lại từ tháng trước" +1.250 · Thứ 7 · 05/09 "Lương tháng 8" +21.750 · Thứ 7 · 05/09 "Gửi tiết kiệm" −3.000 (added after the salary, so listed first). Net Thu = 20.000.

## Savings (7.0, D50)
**Wallets draft (12/11/2026, planned):** the same transfers split over two wallets: **Quỹ chung** (default, amber) = base 1.000 + 4.000 (05/07) − 2.000 (14/08) = **3.000**; **Mua xe** (user wallet, blue) = 3.000 (05/10/2026, Tháng 10/2026) = **3.000**. Total savings 6.000 and Tổng tài sản 16.500 are unchanged. Round 2 adds an empty user wallet **Du lịch** (teal, 0, no transfers) to show the list; 7.4 shows Quỹ chung (3.000, Gửi +4.000 · Rút −2.000). Savings goals: Mua xe 10.000 (3.000 = 30%, Còn 7.000), Du lịch 5.000 (0%), Quỹ chung none. 5.10 (Gửi vào, 05/10) puts 3.000 into Mua xe, which held 0 before; 5.10 (Rút ra) asks 8.000 from Quỹ chung (3.000) and shows the error. 7.3 deletes Mua xe: 1 transfer (3.000) moves to Quỹ chung.

| Date | Period | Direction | Amount | Fund after |
|---|---|---|---|---|
| — | (none) | Số dư ban đầu (D52) | 1.000 | 1.000 |
| 05/07/2026 | Kỳ lương 5/7 – 4/8 | Gửi vào | 4.000 | 5.000 |
| 14/08/2026 | Du lịch Đà Lạt | Rút ra | 2.000 | 3.000 |
| 05/09/2026 | Tháng 9/2026 | Gửi vào | 3.000 | 6.000 |

Fund card: **6.000** · Gửi +7.000 · Rút −2.000 (the base is not in "Gửi"). The 5.1 button shows "Quỹ 6.000". On 5.10 (create, Tháng 9, drawn as if on 05/09) the fund shows 3.000, the balance before that deposit; on 5.10 (edit, Du lịch Đà Lạt, today) it shows 8.000, the current balance without that withdrawal (6.000 + 2.000).

*The full list of 40 expenses isn't spelled out. The prototype seed may add filler Sinh hoạt entries so the totals above match.*

---
## 2.0 wireframe changes (26/10/2026)
`wireframes.html` now shows the **active period "Tháng 10/2026"** (the app opens on it) with the detailed data above, which was "Tháng 9/2026" before; dates move by one month (e.g. 30/09 → 26/10, 05/09 → 05/10, salary "Lương tháng 9"). Tháng 9/2026 becomes a past, read-only period (Thu +12.000, Chi −10.750, 36 entries, Số dư 1.250 = the carry-over into October). Total wealth on 7.0 = 6.000 + 10.500 = **16.500**; creating "Tháng 11/2026" carries over **+10.500**. The 7.0 transfer of 05/10/2026 belongs to Tháng 10/2026. The user in 2.0 is "Lan", the account "luu.minh" (made up).

## 1.1 removed (29/10/2026)
A new user is named "Bạn" until they rename themselves on 2.0 (pencil → 2.1). The sample user stays "Lan".

## 3.0 merged into 7.0 (29/10/2026)
7.0 Tiết kiệm now starts with the total wealth (16.500, bar 36% / 64%) and the active period card (10.500), then the fund (6.000, Gửi +7.000 · Rút −2.000) and the transfers. With no savings the total is the period Số dư alone (no bar).

## 1.0 removed (29/10/2026)
A new account goes from 8.1 to 2.0 as "Bạn" with the first period "Tháng <month>" created automatically.

## Plain categories (29/10/2026)
A new category is not a goal by default (Đặt làm mục tiêu off): no planned amount, no card on 5.2, but selectable on 5.4 and counted in the 5.3 charts. All categories drawn in the sample data (Nhà ở, Gia đình, Mua sắm, Đi lại, Sức khỏe) are goals, so no numbers change. The only plain category drawn is **Giải trí** (icon movie, nothing spent: 0), shown on 5.2 only (`#s5-2`, `#s5-2b`, `#s5-2c`); it is not in the 5.4 picker, so no total changes.

## Theme preview (6.4)
The 6.4 preview uses its own demo period, not the user's data: **Kỳ mẫu** (01/11/2026 → chưa kết thúc) · Còn lại 5.000 · Số dư 5.200 (reserve 200) · Thu +8.000 · Chi −2.800 · Chi tiêu (12) / Thu nhập (1). Thứ 6 · 06/11 −145: Ăn sáng 30 (Sinh hoạt) · untracked 40 · Xăng xe 50 (Đi lại) · Cà phê 25 (Sinh hoạt). Thứ 5 · 05/11 −320: Đi chợ 120 (Sinh hoạt) · Quà sinh nhật 200 (Mua sắm, red at the 200 threshold). The current theme is Xanh ngọc.

## Calendar over two months (5.3, calendar-only example)
Period 28/11/2026 → 28/12/2026 (not in the 4.0 list). Chi per day: November 28: 310, 29: 190, 30: 270; December 1: 240, 2: 180, 3: 350, 4: 290, 5: 620, 6: 410, 7: 200, 8: 160, 9: 330, 10: 280, 11: 520, 12: 380, 13: 210, 14: 170, 15: 300, 16: 260, 17: 340, 18: 480, 19: 360, 20: 190, 21: 230, 22: 310, 23: 270, 24: 540, 25: 450, 26: 220, 27: 180, 28: 200. Every other day of the two months is outside the period and shows nothing.

## Desktop frames (07/11/2026)
`wireframes-desktop.html` uses the same Tháng 10/2026 numbers (Còn lại 10.100, Thu +20.000, Chi −9.500, Số dư 10.500, goals and Sinh hoạt as above). Its sheet shows the five most recent days; 25/10 and 26/10 are the entries above, and 22–24/10 add entries that match the calendar's day totals: 22/10 Ăn trưa 70 (Sinh hoạt), Tai nghe 200 (Mua sắm) = 270 · 23/10 Đi chợ 92, Cà phê 35, Ăn tối 132 (Sinh hoạt), Đổ xăng 51 (Đi lại) = 310 · 24/10 Tiền điện 646 (Nhà ở), Ăn sáng 40 (Sinh hoạt), untracked 44 = 730. Tháng 9/2026 (past, read-only) shows 30/09 Đi chợ 92 and Tiền điện 646. The sidebar and 4.0 list nine more made-up periods so the list is long enough to judge: Tháng 1–6/2026 and Tháng 10–12/2025 (Thu / Chi / entries: T6 18.500 / 11.200 / 41, T5 17.800 / 12.400 / 44, T4 16.000 / 10.900 / 39, T3 16.000 / 11.600 / 40, T2 15.500 / 9.800 / 33, T1 21.000 / 13.700 / 52, T12/2025 15.000 / 12.100 / 47, T11/2025 14.000 / 9.200 / 35, T10/2025 14.000 / 10.400 / 38). These periods have no detailed entries.
