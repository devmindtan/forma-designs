# robot-nhen — robot nhện 4 chân tự cân bằng

- **Phiên bản hiện hành:** v1.6.0 (2026-12-28) — `releases/v1.6.0/`, chưa in thử (từ v1.4.1 trở về trước: hốc servo đùi và gá hông nông khoảng 2 mm, đừng in)
- **Firmware:** ~/Documents/code/robot-nhen-firmware (repo riêng; mạch: docs/mach.md)
- **Nguồn:** `src/gen_nhen.py` → `src/robot_nhen.forma` (đứng); `python3 gen_nhen.py <file> af=-10 at=-70` → tư thế nghỉ. File in: `python3 xuat_in.py <thư mục>`.

Thân tròn Ø110 + vòm, 4 chân nhện xếp chéo, mỗi chân 3 servo (xoay hông, nâng đùi, gập gối). Chân bên phải là bản đối xứng gương của chân bên trái (nhìn trên cân đối, không xoay chong chóng). Cao ~100 mm (đứng), sải ~260 mm.

## Chi tiết in

| # | Chi tiết | SL | Vật liệu | Hướng in / support |
|---|---|---|---|---|
| 1 | than | 1 | PETG | đáy xuống; support dưới đáy quanh 4 cổ ôm |
| 2 | nap_vom | 1 | PETG | miệng xuống; support cây bên trong vòm |
| 3 | san_mach (4 cột, trụ PCA9685 + BMS) | 1 | PETG | phẳng, không support |
| 4 | san_pin (khung giữ hộp pin) | 1 | PETG | phẳng |
| 5 | mat_to | 2 | PETG đỏ | không support |
| 6 | mat_nho | 2 | PETG đỏ | không support |
| 7 | ga_hong_trai / ga_hong_phai | 2 + 2 | PETG | vành lên; support trong hốc servo |
| 8 | dui_trai / dui_phai | 2 + 2 | PETG | miệng hốc servo úp xuống bàn; support trong hốc |
| 8a | ma_dui_sau (má sau đùi, dán keo) | 4 | PETG | mặt ngoài xuống, khấc hướng lên, không support |
| 8b | ma_dui_trai / ma_dui_phai (má trước đùi, hốc càng servo) | 2 + 2 | PETG | mặt ngoài xuống, hốc càng hướng lên, không support |
| 9 | cang_chan_trai / cang_chan_phai | 2 + 2 | PETG | má sau nằm trên bàn; support nhỏ dưới cẳng |
| 9b | ma_cang_trai / ma_cang_phai (má trước cẳng, hốc càng servo) | 2 + 2 | PETG | mặt ngoài xuống, hốc càng hướng lên |
| 10 | dem_chan_trai / dem_chan_phai | 2 + 2 | PETG | miệng ống xuống |
| 11 | kep_day (kẹp dây, cắm hốc đỉnh vòm đùi + nhỏ keo) | 4 | PETG | nằm nghiêng như file, không support |

**Toàn bộ in PETG** (người dùng 2026-12-22: chỉ có PETG). Lớp 0.2, 4 vòng thành, infill 25%; đầu phun ~240 °C, bàn ~80 °C, quạt 30–50 %; support khoảng hở Z 0.25 (PETG dính support chặt hơn PLA). Ảnh: `releases/v1.6.0/images/03_tach_roi.png`.

## Linh kiện mua (kích thước GIẢ ĐỊNH — chưa đo)
- 12 × SG90 (người dùng: 22.2 × 11.8, cao tổng 32 tới đỉnh trục → thân cao khoảng 24.2; hốc 23.6 × 13.0, đáy hốc cách bậc đỡ tai 18.3; lỗ tai cách 27.6 — GIẢ ĐỊNH; **dây ra ở đầu gần trục** — người dùng). **Dùng càng 1 tay có sẵn** (người dùng đo: dài 21.5, moay-ơ Ø7.5, đỉnh cao 9.5 so với mặt servo, đầu Ø5, tay dày 2) đặt vào hốc càng trên chi tiết, khóa bằng vít tâm (lỗ đầu vít Ø5.4).
- **ESP32 WROOM D1 mini** 39 × 30 (USB-C nhô ra ~41, người dùng đo 2026-12-22) — không có lỗ vít: nằm trong **khung giữ** trên san_mach (khe 0.5, cao 3, hở đầu USB-C + nút RST). Hàn dây thẳng vào lỗ chân, không hàn header chĩa xuống; PCA9685 62.5 × 25.4 (lỗ 55.9 × 19.05, GIẢ ĐỊNH) trên 4 trụ cao 4, hàng chân cắm servo quay ra ngoài, đầu cắm chui qua khe lớn trên san_pin (chừa 21.5 trên mặt bo); MPU6050 21 × 16; hạ áp 5–6 V 5 A loại nhỏ 22 × 17
- **Hộp pin có sẵn** 2 × 18650 nằm cạnh nhau (73.2 × 40.5 × 20, người dùng đo), dán băng dính/quai dán 10 mm qua 2 khe trên san_pin
- **Nguồn** (theo `robot-nhen-firmware/docs/mach.md`; kích thước GIẢ ĐỊNH cỡ phổ biến, đo thật rồi báo):
  - Mạch sạc 2S Type-C 37 × 18 ([icdayroi](https://icdayroi.com/mach-sac-pin-18650-3-6v-sang-2s-2a-8-4v-type-c), 5 V vào → 8.4 V 1.1 A, **không có bảo vệ**): trong thân phía sau, đỡ bằng 2 ray + 1 khối đỡ có gờ chặn (cắm sạc không đẩy mạch lùi); đầu cổng USB-C bằng mặt ngoài thân, lỗ bầu dục vừa cổng + 0.3. Dán keo 2 mặt.
  - BMS HX-2S-JH20 (chừa 50 × 23 × 3.5): đặt lên 4 trụ phía trên ESP32, dán băng xốp. Hạ áp B MP1584 (22 × 17 × 4): dán trên san_pin cạnh MPU6050.
  - Hạ áp A XL4015 5 A (54 × 23 × 14): giữa 4 servo xoay, áp vào **mặt dưới san_mach** (mặt hàn dán băng xốp 0.8, linh kiện quay xuống), 2 dây rút ≤ 4.8 qua 4 khe. Chỉnh điện áp ra TRƯỚC khi gắn.
  - Công tắc bập bênh 6 A (mặt 21 × 9.6, lỗ 19.1 × 6.9 theo bản vẽ NSX): thành thân 162°, cạnh cổng sạc. Đi trên dây dương sau BMS.
- Vít M2 × 8 (tai servo đùi + gối 16, vít tâm càng 12: vít kèm servo có thể ngắn vì phải qua 2 mm nhựa); M2 × 6 (tai servo xoay 8, sàn mạch 3, PCA9685 4); **M2.5 × 6 × 4** (sàn pin vào cột). **M3**: 4 × M3×6 (trục phụ đùi), 4 × M3×5 (trục phụ gối; chỉ có M3×6 thì kê thêm 1 vòng đệm M3 dưới đầu vít; M3×10 ghi ở v1.3.0 đâm vào servo gối), 4 × M3×12 (má đùi vào cầu nối), 4 × M3×16 (má cẳng vào cầu nối).

## Lắp ráp
1. Bắt 4 servo xoay vào hốc đáy thân (trục chĩa xuống, 2 vít M2 qua tai).
2. Mỗi chân: thả servo nâng đùi vào hộp ga_hong, servo gối vào hộp dui từ phía trục (tai nằm trong rãnh), luồn đầu cắm + dây xuống lỗ lớn đáy hốc TRƯỚC rồi mới ấn servo, vít M2 × 8 qua cả 2 tai.
   Dán ma_dui_sau vào đùi (khấc vào hốc): chà nhám 2 mặt, keo 2 thành phần; lắp thử vào gá hông để chỉnh thẳng rồi mới để khô.
3. Đặt càng servo vào hốc càng của ga_hong / ma_dui / ma_cang (càng gối chếch 30° ra ngoài). Đặt servo về góc lắp, ấn cả cụm lên trục servo, vặn vít tâm.
4. Bắt dem_chan (PETG) chụp mũi chân, nhỏ keo. PETG cứng và trơn hơn TPU: dán thêm miếng cao su mỏng hoặc bọc ống co nhiệt ở mũi để chân bám sàn.
5. Treo XL4015 dưới san_mach, đặt ESP32 vào khung, bắt PCA9685 bằng 4 vít M2 × 6, đặt BMS lên 4 trụ; đặt san_mach lên 3 gờ đỡ trong miệng thân (3 khía mép sàn trùng 3 rãnh khóa); hộp pin (đặt vào khung, quai dán) + MPU6050 + MP1584 lên san_pin, vặn vít M2.5 × 6 vào 4 cột. Cắm 12 dây servo từ trên qua khe lớn, sau khi đã vặn san_pin.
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

- Dây SG90 ra ở **đầu gần trục**. Khi nhét servo vào hộp, luồn đầu cắm + dây xuống lỗ lớn đáy hốc trước (thanh ngang bắt vít tai nằm phía trên lỗ này).
- Dây servo đùi: ra **lỗ vuông trên mặt trên gá hông** → đi khuất dưới đáy thân → vào thân qua lỗ ô-van đáy thân cạnh chân đó. Không có gì nhô dưới đáy gá hông (nằm nghỉ không cấn).
- Dây servo gối: ra khe hộp servo gối trên đùi → **kẹp dây** (in rời, đỉnh vòm đùi) → về gá hông → cùng lỗ ô-van.
- Dây servo xoay: nằm sẵn trong thân. Chừa dây chùng ~3 cm ở mỗi khớp. Lên các tầng: 7 lỗ dây + 1 lỗ lớn trên sàn mạch, 6 lỗ + khe đầu cắm servo trên sàn pin.

## Khe hở lắp ghép (máy in sai số lớn: **tối thiểu 0.3 mm/phía** — người dùng 2026-12-23)

| Chỗ | Khe |
|---|---|
| Hốc servo | 0.4/phía |
| Hốc tay càng servo | 0.4/phía |
| Lỗ vít M3 qua / hốc đầu M3 | Ø3.6 / Ø6.2 |
| Gờ chống xoay cầu nối ↔ má | 0.3 |
| Lỗ mồi vít tự ren (M3 Ø2.5–2.6, vít càng Ø1.5) | nhỏ có chủ ý |
| Ray / khối chặn mạch sạc, rãnh khóa nắp, đệm chân, hốc kẹp dây | 0.3 |

## Giới hạn đã biết
- Kích thước servo/mạch là giả định → in thử 1 ga_hong + 1 servo trước.
- SG90 bánh răng nhựa: dư mô-men ~2 lần khi đi; dễ mẻ răng khi rơi.

## Khớp càng chữ U
- Má trước (ma_dui, ma_cang) mặt phẳng có **hốc càng servo** như gá hông; bắt bằng **1 vít M3** + **gờ/then bầu dục chống xoay**.
- Má sau xoay quanh vít M3 đồng trục ở lưng servo, đầu vít **chìm** trong má (đùi, gối: M3 × 6; ren ăn vào gá hông/đùi, lỗ má xoay Ø3.6; không siết chết).
- Lắp: servo vào hộp → lồng thân đùi/cẳng, vít M3 má sau → bắt càng vào má trước → ấn má lên trục servo, ăn gờ chống xoay → vít M3 má vào cầu nối → vít tâm càng.
- In đùi/cẳng chân nằm trên má sau, **cần support dưới cầu nối**.
