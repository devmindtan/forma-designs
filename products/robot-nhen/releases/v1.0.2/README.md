# robot-nhen v1.0.2 — robot nhện 4 chân tự cân bằng (2026-12-22)

Bản vá của v1.0.1 — **dùng bản này** (đùi + cẳng chân đổi hình, không lắp lẫn với v1.0.1). **Chưa in thử.** Kích thước servo, mạch và hộp pin là GIẢ ĐỊNH.

- `print/stl`, `print/3mf`: 14 file, đã xoay hướng in, mỗi file 1 khối (chân trái/phải tách riêng, in mỗi loại × 2).
- `cad/`: STEP từng chi tiết + `robot_nhen_lap_rap.step` / `robot_nhen_lap_rap.glb` (tư thế đứng).
- `images/`: 01 lắp ráp iso · 02 bốn góc · 03 tư thế nghỉ · 04 tách rời (số = cột # dưới) · 05 khớp đồng tâm (4 góc).
- `source/`: `gen_nhen.py` (sinh `robot_nhen.forma`), `xuat_in.py` (file in), `tach_roi.py`.

## Sửa so với v1.0.1
- Khớp gối: hộp servo gối, má càng trước, má càng sau, vòng đỡ đều là **một vòng tròn R11 đồng tâm trục gối** (trước hộp servo R9 lệch tâm 6.5 → bậc khuyết).
- Khớp hông: má sau đùi R8 → R10 bằng má trước.

## Sửa ở v1.0.1 (so với v1.0.0)
- File in **thân**: v1.0.0 chỉ xuất dòng đầu của định nghĩa → thiếu hốc servo xoay, lỗ dây, gá. Đã đủ.
- GLB/STEP lắp ráp: v1.0.0 chỉ có nắp vòm → đủ 41 chi tiết.
- Đùi: đầu vòm nằm gọn trong cầu nối tròn (trước lòi 2 góc vuông). Khuyên dây dời về phía hông, không chồng khe thoát dây.
- Cẳng chân: gốc đoạn cong bắt đầu ở tâm cầu nối, rộng 8.4 (trước lòi 1 gờ vuông sau cột).
- Gá hông: bỏ khe dây cũ trùng khe mới (miệng khoét lởm chởm).

## Ảnh tách rời — số chi tiết
1 than · 2 nap_vom · 3 san_mach · 4 san_pin · 5 mat_to · 6 mat_nho · 7/8 ga_hong trái/phải · 9/10 dui trái/phải · 11/12 cang_chan trái/phải · 13/14 dem_chan trái/phải (TPU)

- **Firmware:** ~/Documents/code/robot-nhen-firmware (repo riêng, chưa tạo)
- **Nguồn:** `src/gen_nhen.py` → `src/robot_nhen.forma` (đứng); `python3 gen_nhen.py <file> af=-10 at=-70` → tư thế nghỉ. File in: `python3 xuat_in.py <thư mục>`.

Thân tròn Ø110 + vòm, 4 chân nhện xếp chéo, mỗi chân 3 servo (xoay hông, nâng đùi, gập gối). Chân bên phải là bản đối xứng gương của chân bên trái (nhìn trên cân đối, không xoay chong chóng). Cao ~100 mm (đứng), sải ~260 mm.

## Chi tiết in

| # | Chi tiết | SL | Vật liệu | Hướng in / support |
|---|---|---|---|---|
| 1 | than | 1 | PLA | đáy xuống; support dưới đáy quanh 4 cổ ôm |
| 2 | nap_vom | 1 | PLA | miệng xuống; support cây bên trong vòm |
| 3 | san_mach (4 cột) | 1 | PLA | phẳng, không support |
| 4 | san_pin (khung giữ hộp pin) | 1 | PLA | phẳng |
| 5 | mat_to | 2 | PLA đỏ | không support |
| 6 | mat_nho | 2 | PLA đỏ | không support |
| 7 | ga_hong_trai / ga_hong_phai | 2 + 2 | PLA | vành lên; support trong hốc servo |
| 8 | dui_trai / dui_phai | 2 + 2 | PLA | nằm, bản đùi xuống; support trong hộp servo gối |
| 9 | cang_chan_trai / cang_chan_phai | 2 + 2 | PLA | nằm phẳng |
| 10 | dem_chan_trai / dem_chan_phai | 2 + 2 | **TPU** | miệng ống xuống |

PLA lớp 0.2, 4 vòng thành, infill 25%. Ảnh: `images/04_tach_roi.png`.

## Linh kiện mua (kích thước GIẢ ĐỊNH — chưa đo)
- 12 × SG90 (22.8 × 12.2 × 22.7, lỗ tai cách 27.6, trục then hoa 21 răng Ø4.9 — GIẢ ĐỊNH). **Không dùng còi**: trục custom in liền chi tiết, vít M2 tâm
- ESP32-S3 DevKit 69 × 26; PCA9685 62 × 25; MPU6050 21 × 16; hạ áp 5–6 V 5 A loại nhỏ 22 × 17
- **Hộp pin có sẵn** 2 × 18650 nằm cạnh nhau (GIẢ ĐỊNH 77 × 41 × 21 — gửi số đo thật), dán băng dính/quai dán 10 mm qua 2 khe trên san_pin; mạch sạc/bảo vệ 2S, công tắc
- Vít M2 × 8 (tai servo 24, còi 24, cột mạch 4)

## Lắp ráp
1. Bắt 4 servo xoay vào hốc đáy thân (trục chĩa xuống, 2 vít M2 qua tai).
2. Mỗi chân: thả servo nâng đùi vào hộp ga_hong, servo gối vào hộp dui từ phía trục (tai nằm trong rãnh), luồn dây qua khe ở đầu hộp, vít M2 qua tai.
3. Đặt servo về góc lắp, ấn lỗ then hoa của ga_hong / dui / cang_chan thẳng vào trục servo, vặn vít M2 tâm qua lỗ đầu vít.
4. Bắt dem_chan (TPU) chụp mũi chân, nhỏ keo.
5. Bắt ESP32 + PCA9685 lên san_mach, đặt san_mach lên miệng thân; hộp pin (đặt vào khung, quai dán) + MPU6050 + hạ áp lên san_pin, vặn vít M2 vào 4 cột.
6. Úp nap_vom, ép 4 mắt vào lỗ (nhỏ keo).

## Tư thế (cho firmware)
| Tư thế | Đùi | Gối (so với đùi) |
|---|---|---|
| Đứng | −30° | +30° |
| Nghỉ (thân chạm đất) | −11° | −70° |
Khởi động: ra lệnh góc nghỉ trước rồi đứng dậy từ từ 1–2 s; tắt: hạ về nghỉ rồi mới ngắt PWM.

## Mạch
I2C chung (SDA/SCL) ESP32 ↔ PCA9685 ↔ MPU6050. Kênh PCA9685: chân 1 = 0–2, chân 2 = 3–5, chân 3 = 6–8, chân 4 = 9–11 (xoay, đùi, gối). Servo cấp từ hạ áp 5–6 V 5 A, không cấp từ ESP32.

## Đi dây (nháp 2026-12-22)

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

## Khớp càng chữ U (nháp 2026-12-22)
- Khớp nâng đùi và khớp gối kẹp servo **hai bên**: má trước ăn then hoa trục servo, má sau xoay quanh **vít M3 × 10** đồng trục ở lưng servo (lỗ má Ø3.4, lỗ mồi Ø2.6 trên vai chốt Ø10). Cần 8 vít M3 × 10 (GIẢ ĐỊNH).
- Lắp: đặt servo vào hộp → luồn má trước vào trục, vặn vít M2 tâm trục → vặn vít M3 qua má sau vào vai chốt (không siết chết).
- In đùi/cẳng chân nằm trên má trước, **cần support dưới má sau và cầu nối**.

## Thông số (mô phỏng lab, viewer/nhen.html)
| Mục | Giá trị |
|---|---|
| Cao thân khi đứng | 70 mm (chỉnh 55–100 trong lab) |
| Đi thẳng | ~24 cm/s, nghiêng ≤ 4° |
| Dốc 10°/20° | lên–xuống được |
| Bậc 8/16 mm | qua được |
| Cầu thang 30 mm | được với bộ gợi ý: gầm 90, mở chân 115, nhấc 30, bước 35, chu kỳ 0.55 |
| Tải servo khi đi | chạm giới hạn SG90 (GIẢ ĐỊNH 0.176 N·m) |

## Cần làm khi in thử
- Đo SG90 thật (thân, tai, then hoa trục, chỗ dây ra) → in thử 1 ga_hong + 1 dui trước.
- In thử then hoa lỗ còi; lỏng thì nhỏ keo, chặt thì báo để nới.
