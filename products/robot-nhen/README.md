# robot-nhen — robot nhện 4 chân tự cân bằng

- **Phiên bản hiện hành:** v1.1.0 (2026-12-22) — `releases/v1.1.0/`, chưa in thử
- **Firmware:** ~/Documents/code/robot-nhen-firmware (repo riêng; mạch: docs/mach.md)
- **Nguồn:** `src/gen_nhen.py` → `src/robot_nhen.forma` (đứng); `python3 gen_nhen.py <file> af=-10 at=-70` → tư thế nghỉ. File in: `python3 xuat_in.py <thư mục>`.

Thân tròn Ø110 + vòm, 4 chân nhện xếp chéo, mỗi chân 3 servo (xoay hông, nâng đùi, gập gối). Chân bên phải là bản đối xứng gương của chân bên trái (nhìn trên cân đối, không xoay chong chóng). Cao ~100 mm (đứng), sải ~260 mm.

## Chi tiết in

| # | Chi tiết | SL | Vật liệu | Hướng in / support |
|---|---|---|---|---|
| 1 | than | 1 | PETG | đáy xuống; support dưới đáy quanh 4 cổ ôm |
| 2 | nap_vom | 1 | PETG | miệng xuống; support cây bên trong vòm |
| 3 | san_mach (4 cột) | 1 | PETG | phẳng, không support |
| 4 | san_pin (khung giữ hộp pin) | 1 | PETG | phẳng |
| 5 | mat_to | 2 | PETG đỏ | không support |
| 6 | mat_nho | 2 | PETG đỏ | không support |
| 7 | ga_hong_trai / ga_hong_phai | 2 + 2 | PETG | vành lên; support trong hốc servo |
| 8 | dui_trai / dui_phai | 2 + 2 | PETG | má sau nằm trên bàn; support trong hộp servo gối |
| 8b | ma_dui_trai / ma_dui_phai (má trước đùi, có lỗ then hoa) | 2 + 2 | PETG | mặt ngoài xuống, moay-ơ dựng đứng, không support |
| 9 | cang_chan_trai / cang_chan_phai | 2 + 2 | PETG | má sau nằm trên bàn; support nhỏ dưới cẳng |
| 9b | ma_cang_trai / ma_cang_phai (má trước cẳng, có lỗ then hoa) | 2 + 2 | PETG | mặt ngoài xuống, moay-ơ dựng đứng |
| 10 | dem_chan_trai / dem_chan_phai | 2 + 2 | PETG | miệng ống xuống |

**Toàn bộ in PETG** (người dùng 2026-12-22: chỉ có PETG). Lớp 0.2, 4 vòng thành, infill 25%; đầu phun ~240 °C, bàn ~80 °C, quạt 30–50 %; support khoảng hở Z 0.25 (PETG dính support chặt hơn PLA). Ảnh: `releases/v1.1.0/images/03_tach_roi.png`.

## Linh kiện mua (kích thước GIẢ ĐỊNH — chưa đo)
- 12 × SG90 (22.8 × 12.2 × 22.7, lỗ tai cách 27.6, trục then hoa 21 răng Ø4.9 — GIẢ ĐỊNH). **Không dùng còi**: trục custom in liền chi tiết, vít M2 tâm
- **ESP32 WROOM D1 mini** 39 × 30 (USB-C nhô ra ~41, người dùng đo 2026-12-22) — không có lỗ vít: nằm trong **khung giữ** trên san_mach (khe 0.5, cao 3, hở đầu USB-C + nút RST). Hàn dây thẳng vào lỗ chân, không hàn header chĩa xuống; PCA9685 62 × 25; MPU6050 21 × 16; hạ áp 5–6 V 5 A loại nhỏ 22 × 17
- **Hộp pin có sẵn** 2 × 18650 nằm cạnh nhau (GIẢ ĐỊNH 77 × 41 × 21 — gửi số đo thật), dán băng dính/quai dán 10 mm qua 2 khe trên san_pin
- **Nguồn** (theo `robot-nhen-firmware/docs/mach.md`; kích thước GIẢ ĐỊNH cỡ phổ biến, đo thật rồi báo):
  - Mạch sạc 2S Type-C 37 × 18 ([icdayroi](https://icdayroi.com/mach-sac-pin-18650-3-6v-sang-2s-2a-8-4v-type-c), 5 V vào → 8.4 V 1.1 A, **không có bảo vệ**): trong thân phía sau, nằm trên 2 ray + 1 cột (z 10), cổng USB-C ló qua lỗ 12.5 × 7 ở thành sau. Dán keo 2 mặt.
  - BMS 2S ≥ 8 A (45 × 20 × 4) và hạ áp B MP1584 (22 × 17 × 4): dán keo 2 mặt lên nắp hộp pin.
  - Hạ áp A XL4015 5 A (54 × 23 × 14): trên san_pin phía y−, kê 2 thanh cao 3 mm.
  - **Công tắc = nút nhấn tự khóa vuông 12 × 12 dày 6.5, nút tròn Ø5.5** (giống xe-tang-trinh-sat; nút ló GIẢ ĐỊNH 4 mm). Nằm trong hốc 12.4 sau thành thân ở 155°, cạnh cổng sạc, dán keo nóng. **Núm nối dài in rời `num_cong_tac`** (đỏ): vành Ø11 kẹt trong hốc nên không rơi, thân Ø8 ló ra ngoài 5 mm (khóa vẫn ló ~3.5), ổ Ø5.8 chụp đầu nút. Lắp núm vào lỗ từ trong trước, rồi đặt công tắc. ⚠ Nút loại này thường chịu ~1–2 A, firmware yêu cầu ≥ 5 A: kiểm số A in trên nút; nếu thấp thì cho nút đóng một MOSFET/relay thay vì đi thẳng dòng servo.
- Vít M2 × 8 (tai servo 24, còi 24, cột mạch 4); **vít M2.5 × 12 × 16** (má trước vào cầu nối, 2 / má × 8 má); **M2.5 × 6 × 4** (sàn pin vào cột) — người dùng có sẵn; M3 giữ cho 8 trục xoay càng U (chịu lực nhất)

## Lắp ráp
1. Bắt 4 servo xoay vào hốc đáy thân (trục chĩa xuống, 2 vít M2 qua tai).
2. Mỗi chân: thả servo nâng đùi vào hộp ga_hong, servo gối vào hộp dui từ phía trục (tai nằm trong rãnh), luồn dây qua khe ở đầu hộp, vít M2 qua tai.
3. Đặt servo về góc lắp, ấn lỗ then hoa của ga_hong / dui / cang_chan thẳng vào trục servo, vặn vít M2 tâm qua lỗ đầu vít.
4. Bắt dem_chan (PETG) chụp mũi chân, nhỏ keo. PETG cứng và trơn hơn TPU: dán thêm miếng cao su mỏng hoặc bọc ống co nhiệt ở mũi để chân bám sàn.
5. Bắt ESP32 + PCA9685 lên san_mach, đặt san_mach lên 3 gờ đỡ trong miệng thân (3 khía mép sàn trùng 3 rãnh khóa); hộp pin (đặt vào khung, quai dán) + MPU6050 + hạ áp lên san_pin, vặn vít M2 vào 4 cột.
6. Ép 4 mắt vào lỗ nap_vom (nhỏ keo). Úp nắp **lệch 15° ngược chiều kim đồng hồ** cho 3 vấu lọt 3 rãnh dọc trên miệng thân, ấn xuống rồi **xoay 15° thuận chiều** là khóa. Mở: xoay ngược rồi nhấc.

## Tư thế (cho firmware)
| Tư thế | Đùi | Gối (so với đùi) |
|---|---|---|
| Đứng | −30° | +30° |
| Nghỉ (thân chạm đất) | −11° | −70° |
Khởi động: ra lệnh góc nghỉ trước rồi đứng dậy từ từ 1–2 s; tắt: hạ về nghỉ rồi mới ngắt PWM.

## Mạch
I2C chung (SDA/SCL) ESP32 ↔ PCA9685 ↔ MPU6050. Kênh PCA9685: chân 1 = 0–2, chân 2 = 3–5, chân 3 = 6–8, chân 4 = 9–11 (xoay, đùi, gối). Servo cấp từ hạ áp 5–6 V 5 A, không cấp từ ESP32.

## Đi dây

- Dây servo đùi: ra khe dưới gá hông → luồn qua khuyên dưới gá hông → vào thân qua lỗ ô-van đáy thân cạnh chân đó.
- Dây servo gối: ra khe trên đùi (gần hông) → luồn qua **khuyên giữ dây** trên đùi → khuyên dưới gá hông → cùng lỗ ô-van.
- Khuyên giữ dây in liền chi tiết: lỗ 9.5 × 4.5 (đầu cắm 7.6 × 2.5 luồn qua được), dây luồn xong không tuột. Luồn dây TRƯỚC khi cắm vào PCA9685.
- Dây servo xoay: nằm sẵn trong thân. Chừa dây chùng ~3 cm ở mỗi khớp cho biên độ xoay ±40° / gập gối.
- Vị trí dây ra của SG90 (đầu xa trục, sát đáy) là GIẢ ĐỊNH — đo servo thật trước khi in.

## Khe hở lắp ghép (cho máy in sai số lớn)

| Chỗ | Khe |
|---|---|
| Hốc servo | 0.4 mm/phía |
| Lỗ quay quanh vít M3 | Ø3.6 (0.3/phía) |
| Lỗ mồi M3 (vặn ren vào nhựa) | Ø2.6 |
| Lỗ vít M2 còi | Ø2.6 |
| Then hoa lỗ còi (ăn trục SG90) | +0.15 bán kính — in thử 1 mẫu trước; lỏng thì nhỏ keo |
| Vai chốt ↔ má càng U | 0.4 |
| Khe dây / lỗ dây | 6.5 × 6.5 / 13 × 7 |

## Giới hạn đã biết
- Kích thước servo/mạch là giả định → in thử 1 ga_hong + 1 servo trước.
- SG90 bánh răng nhựa: dư mô-men ~2 lần khi đi; dễ mẻ răng khi rơi.
- Khớp nâng đùi/gối chỉ đỡ một phía (trục servo).

## Khớp càng chữ U
- **Má trước tách rời** (v1.1.0): càng U liền khối không ấn được lỗ then hoa vào trục servo. Lắp: (1) đặt servo vào hộp; (2) lồng thân đùi/cẳng vào, má sau quanh vít M3 ở lưng servo; (3) ấn má trước thẳng vào trục servo theo trục; (4) vặn 2 vít M2.5 × 12 qua má trước vào đầu cầu nối (lỗ mồi Ø2.1, lỗ má Ø2.9, hốc đầu vít Ø5.2).
- Khớp nâng đùi và khớp gối kẹp servo **hai bên**: má trước ăn then hoa trục servo, má sau xoay quanh **vít M3 × 10** đồng trục ở lưng servo (lỗ má Ø3.4, lỗ mồi Ø2.6 trên vai chốt Ø10). Cần 8 vít M3 × 10 (GIẢ ĐỊNH).
- Lắp: đặt servo vào hộp → luồn má trước vào trục, vặn vít M2 tâm trục → vặn vít M3 qua má sau vào vai chốt (không siết chết).
- In đùi/cẳng chân nằm trên má trước, **cần support dưới má sau và cầu nối**.
