# Kế hoạch khung xe — xe-tang-tan-cong

Ngày 2026-12-16. Trạng thái: **kế hoạch, chưa vẽ**. Súng (v1.1.2) vẫn đang thử song song.

## 0. Linh kiện đã chốt (người dùng 2026-12-16)
| Linh kiện | SL | Ghi chú / kích thước giả định (đo lại khi có hàng) |
|---|---|---|
| Motor JGA25-370 có encoder Hall (6 dây) | 2 | thân Ø25, dài ~65 cả encoder, trục D 4 mm; chọn 6 V ~200–300 rpm hoặc 12 V tuỳ pin |
| TB6612FNG | 1 | 2 kênh 1.2 A (đỉnh 3.2 A), mạch ~20 × 20 |
| ESP32 WROOM-32 D1 mini (ESP32 thứ 2: motor + cảm biến) | 1 | ~39 × 31; nối ESP32-CAM qua UART |
| ESP32-CAM AI Thinker (giữ từ xe trinh sát) | 1 | trong tháp, nhìn theo nòng |
| Pin 2 × 18650 (7.4 V) + BMS/sạc 2S | 1 bộ | hộp pin đặt sát sàn, giữa 2 xích |
| INA219 | 1 | đường nguồn chính: dòng kẹt, áp pin |
| MPU6050 | 1 | giữa xe, gần trọng tâm |
| VL53L0X | 1 | mũi xe |
| Buck 5 V ≥ 3 A (cấp ESP32 + servo) | 1 | |

Điều khiển: PID tốc độ từng xích (encoder) + giữ hướng (MPU6050) — viết ở repo firmware.

## 1. Mục tiêu
- Chở được module súng (~173 × 73 × 97, nặng hơn tháp camera nhiều) và cho tháp pháo **xoay 360°**.
- **Linh hoạt và mạnh hơn** xe trinh sát: kéo tải nặng hơn, leo dốc tốt hơn, không lật khi bắn.
- **Tận dụng phần nhúng của xe trinh sát** (ESP32-CAM, cách đi dây dupont, firmware chung repo `xe-tang-robot-firmware`), chỉ thêm, không làm lại.

## 2. Học từ xe tăng thật
| Đặc điểm xe thật | Áp dụng cho bản in |
|---|---|
| Lái ở trước, tháp ở giữa, động cơ + truyền động ở sau (bố cục kiểu Renault FT, dùng trên Abrams, Leopard 2, T-90) | Pin + mạch ở trước/giữa thấp, tháp ở giữa, motor ở sau (bánh sao sau) → trọng tâm thấp, giữa xe |
| Giáp mũi dốc (glacis), "mỏ" vát xuống (M1 Abrams) | Mũi vát 2 mặt: chống vấp khi leo, trông hầm hố hơn |
| Thân sau nhô cao chứa động cơ | Gồ sau chứa motor + quạt/khe tản nhiệt giả |
| Bánh tì trên giảm xóc riêng từng bánh, con lăn đỡ xích trên | Giữ giảm xóc tay đòn của trinh sát v2.x, tăng 6 → 7 bánh/bên, thêm 2 con lăn đỡ xích |
| Váy che xích (side skirt) | Váy rời bắt vít, che xích và bánh, thay được khi gãy |
| Tháp thấp, rộng, nòng dài vượt mũi xe | Vòng xoay tháp đường kính lớn (~90), nòng ló trước mũi |

## 3. Phần tận dụng từ xe trinh sát (v2.1.0)
| Giữ nguyên | Đổi |
|---|---|
| ESP32-CAM AI Thinker + ống che sáng, giữ bằng rãnh U (đặt trong tháp, nhìn theo nòng) | Motor TT 1:48 → **JGA25-370 (12 V hoặc 6 V, ~130–300 rpm)** hoặc N20 hộp số kim loại: mạnh hơn, bánh răng không mòn |
| Pin 2 × 18650 (7.4 V), TP4056 → nên đổi mạch sạc 2S/BMS 2S | L298N (sụt ~2 V, nóng) → **TB6612FNG** (2 kênh 1.2 A) hoặc **DRV8871 × 2** nếu dùng JGA25 |
| Công tắc 12 × 12, dupont, vít M3 | Giảm xóc tay đòn + lò xo: giữ, chỉnh độ cứng cho tải nặng |
| Xích, bánh sao, trục thép Ø3: giữ kiểu ghép | Thân dài ~240–260, rộng ~160 (chứa vòng tháp) |

**Giới hạn lớn:** ESP32-CAM chỉ còn rất ít chân trống (camera chiếm hầu hết). Hướng đề xuất:
- Thêm **PCA9685** (I2C, 16 kênh PWM) cho servo/đèn; hoặc
- Thêm **ESP32 thứ 2** (WROOM D1 mini) lo motor + cảm biến, ESP32-CAM chỉ phát hình; nối UART.
Khuyến nghị: ESP32 thứ 2 — tách việc rõ, dễ debug, chân thoải mái.

## 4. Cơ cấu cần điện hoá cho súng
| Việc | Linh kiện đề xuất |
|---|---|
| Xoay tháp 360° | Motor N20 + bánh răng vòng trong + công tắc hành trình/cảm biến Hall để biết góc 0 |
| Nâng hạ nòng | Servo SG90/MG90S (±10°) |
| Lên đạn (thay tay quay) | Motor N20 1:100 kéo bánh răng khuyết, cảm biến công tắc nhỏ báo đã lên đạn |
| Cò | Servo micro nhả cần đỏ |

## 5. Cảm biến đề xuất
| Ưu tiên | Cảm biến | Để làm gì |
|---|---|---|
| Cao | **MPU6050 / ICM-42688** (IMU) | Biết xe nghiêng/sắp lật, giữ hướng khi chạy thẳng, ổn định nòng |
| Cao | **VL53L0X/VL53L1X** (ToF laser) ở mũi | Đo khoảng cách chướng ngại, đo cự ly mục tiêu khi ngắm |
| Cao | Đo áp pin (cầu chia áp vào ADC) | Báo pin yếu, tự dừng trước khi pin 18650 xả sâu |
| Vừa | **INA219** | Dòng motor → phát hiện kẹt xích/kẹt súng |
| Vừa | Encoder Hall trên motor (JGA25 có sẵn bản encoder) | Chạy thẳng, quay đúng góc |
| Vừa | Hall/công tắc hành trình tháp | Góc 0 của tháp |
| Thấp | HC-SR04 sau đuôi | Lùi không đâm |
| Thấp | Cảm biến IR nhận "trúng đạn" (TSOP38238) | Chơi đối kháng kiểu laser tag giữa 2 xe |

## 6. Đèn đề xuất
| Đèn | Vị trí | Ghi chú |
|---|---|---|
| 2 LED trắng 5 mm / 1 W (đèn pha) | Mũi | Bật qua MOSFET; tự bật khi camera tối |
| LED đỏ (đèn hậu, sáng khi phanh/lùi) | Đuôi | |
| **WS2812B** dải 4–6 bóng | Vòng tháp hoặc hai bên | Trạng thái: pin, kết nối, đã lên đạn |
| LED đỏ/laser 5 mW dưới nòng | Nòng | Chấm ngắm hiện trên camera (**không chiếu vào mắt**) |
| LED nháy đầu nòng | Đầu nòng | Hiệu ứng khi bắn |

## 7. Lộ trình
1. **Chốt linh kiện** (motor, driver, ESP32 thứ 2, pin) — cần người dùng xác nhận, có kích thước thật.
2. Phác khung: bố cục, vòng tháp, chỗ pin/mạch, tính trọng tâm khi có súng.
3. Hệ xích + giảm xóc 7 bánh, váy xích.
4. Vòng xoay tháp + đế gắn module súng.
5. Điện hoá lên đạn + cò (bản v2 của súng).
6. Lỗ/hốc cho cảm biến + đèn, máng đi dây.
7. Firmware: làm ở repo `xe-tang-robot-firmware` (không trong repo này).

## Tham khảo
- [Main battle tank — Wikipedia](https://en.wikipedia.org/wiki/Main_battle_tank)
- [M1 Abrams — Tanks Encyclopedia](https://tanks-encyclopedia.com/coldwar/US/M1_Abrams.php)
- [How M1 Tanks Work — HowStuffWorks](https://science.howstuffworks.com/m1-tank.htm)
- [RoboTank-ESP32 (L298N, HC-SR04, WS2812B)](https://github.com/rmaryan/RoboTank-ESP32)
- [Wi-Fi tank với ESP32-CAM + MPU6050 — DFRobot](https://community.dfrobot.com/makelog-312668.html)
- [Fully 3D Printed Tank — HowToMechatronics](https://howtomechatronics.com/projects/fully-3d-printed-tank-tracked-robot-platform/)

## Nháp 1 — bố cục (2026-12-16)
![](khung_xe_bo_cuc_nhap1.png)
Nguồn: [khung_xe_bo_cuc_nhap1.forma](khung_xe_bo_cuc_nhap1.forma) (khối giả, chưa phải chi tiết in).
- Bao: dài ~261 (cả xích), rộng 172 (cả váy), cao ~167 (cả súng). Thân dưới rộng 100, sàn trên 166, vòng tháp Ø96.
- 2 motor ngang ở đuôi **so le 28 mm** (2 motor dài 70 không đặt thẳng hàng được trong lòng rộng 96).
- Pin nằm sàn giữa xe dưới tháp; MPU6050 trên pin (gần trọng tâm); ESP32 sau pin; TB6612 + VL53L0X ở mũi.
- Kiểm: 16 khối, 120 cặp giao = 0.
- Còn mở: module súng cao 97 → xe cao, trọng tâm cao; cân nhắc hạ súng thấp vào tháp.

## Nháp 2 — chi tiết thân dưới (2026-12-16)
Nguồn: `src/khung-xe/gen_khung.py` → `src/khung-xe/khung_xe.forma`; cảnh lắp `work/khung-xe/xe_khung.forma`. Súng tạm ẩn (người dùng: súng còn đang nghiên cứu).

![](khung_xe_nhap2_lap.png)
![](khung_xe_nhap2_tach_roi.png)

| # | Chi tiết | SL | Nguồn |
|---|---|---|---|
| 1 | `than` — thân dưới 219 × 160 × 44.5 | 1 | mới |
| 2 | `nap_than` — nắp + cánh che xích, lỗ vòng tháp Ø80 | 1 | mới |
| 3 | `noi_motor` — nôi 2 motor | 1 | mới |
| 4 | `dai_motor` — đai ép motor (4 × M3 × 16) | 1 | mới |
| 5 | `truc_noi_jga` — khớp nối trục D Ø4 | 2 | mới (ngoài giống trinh sát) |
| 6 | `banh_sao` | 2 | trinh sát v2.1.0 |
| 7 | `banh_dan` | 2 | trinh sát v2.1.0 |
| 8 | `banh_do` (5 bánh tì/bên) | 10 | trinh sát v2.1.0 |
| 9 | `nap_truc` | 12 | trinh sát v2.1.0 |
| 10 | `mat_xich` (48/bên) | 96 | trinh sát v2.1.0 |

- 2 motor đồng trục ở đuôi, giữ bằng nôi + đai (không cần biết lỗ vít mặt motor). Trục ra JGA25 giả định lệch tâm 7.5 → motor đặt lệch ngang.
- Trục bánh: thép Ø3 cắm lỗ kín Ø3.2 sâu 14 trong vấu thành. Bánh dẫn x 189 → 48 mắt xích/bên.
- Pin sàn giữa dưới vòng tháp (4 vấu định vị); trụ mạch cho ESP32, TB6612, buck, INA219, MPU6050 (lỗ giả định).
- Mũi: cửa sổ VL53L0X 14 × 6, 2 lỗ đèn pha Ø5. Đuôi: lỗ công tắc Ø6, lỗ USB-C 10 × 4.
- Xe: dài ~233, rộng ~232 (cả nắp trục), cao 61 (chưa tháp).

| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Va chạm | 38 chi tiết cảnh lắp, mọi cặp giao | 0 — Đạt |
| Xích cách nắp | nắp hạ 2 mm vẫn không chạm xích | Đạt |
| In được | thân, nắp, nôi, đai, khớp nối: kín, 1 khối | Đạt |
| Vừa bàn 220 | thân 219 × 160, nắp 207 × 219 | Đạt (sát) |
| Kích thước linh kiện | chưa có hàng | GIẢ ĐỊNH |
| Giảm xóc | chưa làm (bánh cứng) | Chưa |

## Hộp vi sai kép — bản thử quay tay (nháp 1, 2026-12-16)
Người dùng chọn 1 motor chạy + 1 motor lái qua vi sai kép (như xe tăng thật). In thử bộ này trước, chạy ổn mới làm thân.
Nguồn: `src/vi-sai-kep/gen_vi_sai.py` → `src/vi-sai-kep/vi_sai_kep.forma`.

![](vi_sai_kep_nhap1_mo.png)
![](vi_sai_kep_nhap1_tach_roi.png)

- Mỗi bên 1 bộ bánh răng hành tinh (mặt trời 12 / hành tinh 12 × 3 / vành 36 răng trong + 44 răng ngoài), module 1.25.
- Mặt trời 2 bên chung trục lục giác ← núm ĐỎ (motor chạy). Vành 2 bên ← núm XANH LÁ (motor lái) qua S1/S2 đảo chiều.
- Cần (carrier) ra bánh sao, có kim chỉ để nhìn chiều quay.
- Thử: quay đỏ → 2 kim cùng chiều cùng tốc; giữ đỏ, quay xanh → 2 kim ngược nhau.
- Tỉ số: núm đỏ → kim = 0.159; núm xanh → kim = ±0.205.
- Vật tư: thép Ø3 (4 trục dài 60 + 6 chốt hành tinh dài 13.5), 2 vít M3 × 12, mỡ.

| # | Chi tiết | # | Chi tiết |
|---|---|---|---|
| 1 | banh_vao 44T | 12 | num_day (đỏ) |
| 2–3 | can (cần + kim) | 13 | num_lai (xanh) |
| 4–5 | can_trong | 14–15 | s1, s2 |
| 6–11 | hanh tinh × 6 | 16–17 | troi (mặt trời) |
| 18 | truc_luc_giac | 20–21 | vanh |
| 19 | vach_trai | 22 | vo_phai |

| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Bánh răng không kẹt | 22 chi tiết, 231 cặp giao (khe ăn khớp +0.2, vành trong nới 0.8%) | 0 — Đạt |
| Ăn khớp đúng | khoảng cách tâm tính theo module, pha răng đặt theo đường tâm | Đạt (giao = 0 với khe 0.2) |
| In được | 22 chi tiết kín, 1 khối; bánh răng in nằm phẳng | Đạt |
| Chạy thật (ma sát, rơ) | cần in thử | Chưa |

## Hộp vi sai kép + motor + bánh sao (nháp 2, 2026-12-16)
Cảnh: `work/vi-sai-kep/lap_dong_co.forma` (viewer: "Nháp · vi-sai-kep").

![](vi_sai_kep_nhap2_dong_co.png)

- **Motor chạy** JGA25-370 (đỏ/vàng): nằm song song trục, xuyên 2 vách (lỗ Ø25.4 vách phải đỡ thân; mặt hộp số ốp mặt trong vách trái, 2 vít M3 — lỗ cách 17 GIẢ ĐỊNH). Bánh 24T trên trục motor → 26T ngoài vách trái → trục đẩy → 28T trong hộp → bánh vào 44T.
- **Motor lái** N20 có encoder: nằm trong hộp trên giá `gia_n20`, bánh 12T trên trục D Ø3 ăn A2.
- **Bánh sao** trinh sát v2.1.0 cắm thẳng vào trục 2 mặt vát của cần (như khớp nối cũ), vít M3 × 8 + nắp sao.
- Tỉ số: motor chạy → bánh sao 0.147 (JGA25 1000 v/ph 12 V: ~147 v/ph ≈ 0.25 m/s). Motor lái → chênh mỗi bên ±0.205 × tốc N20 (qua A2 16T/12T: ±0.27).
- Rộng bánh sao–bánh sao 129 mm; motor chạy lòi khỏi vách phải 13 mm (về phía sau bánh sao, ngoài vòng xích).

| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Không va chạm | 30 khối (cả motor giả, bánh sao), 435 cặp | 0 — Đạt |
| Thân motor không chạm bánh răng | motor chạy cách tâm 45.4 (vành 28.75 + 12.5), cách 28T 31.45 | Đạt |
| Kích thước motor | chưa có hàng | GIẢ ĐỊNH |

## Vòng bi (2026-12-16, người dùng: "dùng thêm nhiều vòng bi để giảm ma sát")
![](vi_sai_kep_vong_bi.png)

| Vòng bi | Kích thước (trong × ngoài × dày) | SL | Vị trí |
|---|---|---|---|
| 6701ZZ | 12 × 18 × 4 | 2 | Cần (trục ra bánh sao) trong 2 vách — gánh tải xích. Vách có gờ dày thêm 2 phía trong. |
| 683ZZ | 3 × 7 × 3 | 6 | 2 đầu S1, S2, trục đẩy (quay trên thép Ø3 cố định) |
| MR63ZZ | 3 × 6 × 2.5 | 12 | 2 mặt mỗi bánh hành tinh (quay trên chốt thép Ø3) |

- Hốc vòng bi: Ø + 0.06 (ép nhẹ tay), sâu + 0.05. Lỗ qua trục Ø3.5 (không cọ thép).
- Kiểm: 20 vòng bi giả trong cảnh lắp, giao với mọi chi tiết = 0.

## Dung sai cho nhựa in (2026-12-16, người dùng: "nhựa in có sai số, tránh làm sát quá")
| Chỗ | Trước | Nay |
|---|---|---|
| Khe ăn khớp bánh răng ngoài (cộng vào khoảng cách tâm) | 0.2 | **0.4** (backlash ~0.3) |
| Vành răng trong (nới gear 36) | 0.8 % (~0.18) | **2.2 % (~0.5)** |
| Khe dọc trục vành ↔ bích bánh A/B | 0 (cọ) | **0.4** mỗi bên |
| Hốc vòng bi 683 / MR63 / 6701 | Ø +0.06 | **Ø +0.15** |
| Trục cần trong 6701 | Ø12 | **Ø11.9** |
| Lỗ chốt thép Ø3 (ép) | 2.9 | **3.0** (in ra ~2.85); vách phải 3.3 |
| Lỗ lục giác | 8.3 | **8.4** (trục 7.9) |
| Lỗ trục quay trong chi tiết | 3.3 | 3.5 (không cọ, vòng bi gánh) |

**Kiểm biên an toàn:** sinh lại bản *siết thêm 0.25 mm* (khe 0.15, vành 1.1 %) — mọi cặp vẫn giao = 0 → còn ≥ 0.25 mm cho sai số in. Bản danh nghĩa: 1225 cặp (cả motor, bánh sao, vòng bi) giao = 0, mọi chi tiết kín 1 khối.
Khe dọc trục còn lại: hành tinh/mặt trời ↔ đĩa cần 0.5; bánh vào ↔ đĩa cần trong 0.5; A2/B2 ↔ vách 1.0; bánh ngoài vách ↔ vách 1.0.

## Bản quay tay + vòng bi phổ thông (2026-12-16)
Người dùng: dùng vòng bi phổ thông, dễ mua (danh sách shop: 608, 623, 624, 625, 626, 695, F6xx); hộp số **quay tay trước**, chưa gắn motor.
`gen_vi_sai.py` mặc định quay tay; `MOTOR=1 python3 gen_vi_sai.py` sinh lại bản gắn motor. Cảnh viewer: `work/vi-sai-kep/lap_quay_tay.forma`.

![](vi_sai_kep_quay_tay.png)

| Vòng bi | Kích thước | SL | Vị trí |
|---|---|---|---|
| 608ZZ | 8 × 22 × 7 | 2 | trục cần (ra bánh sao) trong 2 vách; trục cần Ø7.95, vai Ø11 tì vòng trong |
| 623ZZ | 3 × 10 × 4 | 7 | 2 vách × (S1, S2, trục lái) + vách phải × trục đẩy |
| 695ZZ | 5 × 13 × 4 | 1 | trục đẩy ở vách trái (cổ Ø4.9) |

- Kiểu mới: **trục thép quay trong vòng bi ở vách**, bánh răng ép chặt lên trục (lỗ Ø3.0) — vòng bi không nằm trong bánh răng nhỏ (623 Ø10 quá to cho bánh 12 răng).
- Bánh hành tinh **không vòng bi** (quay chậm quanh chốt thép Ø3, lỗ Ø3.4 + mỡ) — không có vòng bi phổ thông đủ nhỏ.
- Núm đỏ (Ø24) trên trục đẩy, núm xanh (Ø18) ép trên trục lái — cả hai ngoài vách trái.
- Thép Ø3: 2 × 58 (S1, S2), 67 (đẩy), 66 (lái), 6 × 13.5 (chốt hành tinh).
- Kiểm: 47 khối, 1081 cặp — chỉ còn các mối ép trục thép trong lỗ / vòng trong vòng bi (có chủ đích); bản siết thêm 0.25: 253 cặp bánh răng giao 0.

### Tay quay (2026-12-16, người dùng: "quay thủ công thì phải có cánh tay quay")
![](vi_sai_kep_tay_quay.png)
- **Tay quay chạy (đỏ)**: liền khối với trục đẩy; **tay quay lái (xanh)**: ép trên trục thép lái. Cánh tay 18, tay cầm Ø10 dài 18 (đen) xoay trên vít M3 × 20 (lỗ mồi Ø2.5).
- Vòng quét R 23 quanh mỗi trục: cách bánh sao ≥ 1.3. Kiểm xoay 12 góc (mỗi 30°) × 2 tay quay + 2 tay cầm với bánh sao, nắp sao, vách trái: 144 cặp giao = 0.

### Tách đế + tay quay xanh không chạm bàn (2026-12-16)
- `vo_phai` (chữ L) tách thành **`vach_phai`** + **`de_hop`** (đế 122 × 6 × 54, in phẳng). 2 vách bắt vào 2 đầu đế bằng 4 vít M3 × 12 (lỗ mồi Ø2.5 sâu 12.5 trong đế).
- Bánh lái + tay quay xanh dời lên (xoay quanh A2 thêm 2 răng): trục lái cách mặt bàn 28.5 → tay quay R23 thấp nhất **cách bàn 5.5**. Hộp rộng thêm 6 (U 64).
- Cảnh viewer xoay về **tư thế đặt thật** (đế dưới, đáy z = 0).
- Kiểm: 51 khối, 1275 cặp — chỉ còn mối ép trục thép (có chủ đích); không khối nào xuyên mặt bàn; quét 2 tay quay + tay cầm 12 góc với bánh sao, nắp sao, vách, mặt bàn: 192 cặp = 0.
