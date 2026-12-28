# robot-nhen v1.6.0 — robot nhện 4 chân tự cân bằng (2026-12-28)

**Xếp lại mạch cho đủ chỗ cắm dây servo, nới khớp hông, thân vừa đầu servo thật.** In toàn bộ **PETG**, khe lắp ghép **≥ 0.3 mm/phía** (trừ góc mạch sạc, xem "Giới hạn"). **Bản này chưa in thử.**

**Đo trước khi in san_mach và san_pin** (cỡ mạch là GIẢ ĐỊNH):
1. PCA9685: 62.5 × 25.4, lỗ cách 55.9 × 19.05, hàng chân cắm servo nằm trong khoảng 1.3–9.7 mm từ mép dài; tụ và cầu đấu cao < 13 mm tính từ mặt bo (cao hơn thì hàn nằm).
2. XL4015: 54 × 23 × 14. Chỗ trống giữa 4 servo rộng 24 mm, loại rộng 26 không vừa.
3. BMS: tối đa 50 × 23 × 3.5. MP1584: 22 × 17 × 4.

**Đo trước khi in ga_hong, ma_dui, ma_cang:** từ mặt trên thân servo tới đỉnh càng, thiết kế dùng 9.5 mm (có thể thật gần 10).

- `print/stl`, `print/3mf`: 20 file, đã xoay hướng in, đơn vị mm, mỗi file 1 khối (`_trai`/`_phai` in mỗi loại × 2; `mat_to`, `mat_nho` × 2; `kep_day` × 4; `ma_dui_sau` × 4, dùng chung trái và phải).
- `cad/`: STEP từng chi tiết + `robot_nhen_lap_rap.step` / `.glb` (tư thế đứng).
- `images/`: 01 lắp ráp · 02 bốn góc · 03 tách rời (số = danh sách dưới) · 04 nằm nghỉ · 05 phía sau · 06 bên trong · 07 nắp lật · 08 cắt qua mạch sạc · 09 một chân tách khớp · 10 hướng in · 11 cẳng chân · 12 thanh bắt vít tai servo · 13 cắt qua trục gối.
- `source/`: `gen_nhen.py`, `robot_nhen.forma`, `xuat_in.py`, `tach_roi.py`, `anh_phat_hanh.py`.

## Mới so với v1.5.0
In lại **than, san_mach, san_pin**. 17 file còn lại không đổi hình. Ba món này đi cùng nhau: san_mach mới cần san_pin mới; than v1.5.0 lắp được với hai sàn mới nhưng cấn đầu servo.
- **than**: lỗ đầu servo xoay hình lỗ khóa, chừa vòm nhỏ cạnh trục (tổng 14.5, người dùng đo); vành cổ Ø28.8 → Ø27.6 và ngắn 0.5 (in thử: khớp hông chật); 3 gờ đỡ sàn mạch xiên, không support; khối đỡ mạch sạc hẹp 1 mm.
- **san_mach**: 4 trụ bắt PCA9685, 4 trụ đỡ BMS phía trên ESP32, 4 khe dây rút treo XL4015 ở mặt dưới, cột cao 19.
- **san_pin**: khe 60 × 14.9 cho đầu cắm servo chui lên (chừa 21.5 mm trên mặt bo PCA9685); lưng hộp pin không còn mạch.

## Vít
| Vít | SL | Chỗ | Lỗ rộng / lỗ ăn ren |
|---|---|---|---|
| M3 × 6 | 4 | trục **xoay** sau của đùi | má xoay Ø3.6 / Ø2.6 |
| M3 × 5 | 4 | trục **xoay** sau của gối (M3 × 6 thì kê 1 vòng đệm M3) | má xoay Ø3.6 / Ø2.6 |
| M3 × 12 | 4 | má đùi → cầu nối | Ø3.6 / Ø2.5 |
| M3 × 16 | 4 | má cẳng → cẳng | Ø3.6 / Ø2.5 |
| M2 × 8 | 28 | tai servo đùi + gối (16), vít tâm càng (12) | — / Ø1.6; vít tâm lỗ Ø2.6 |
| M2 × 6 | 15 | tai servo xoay (8), sàn mạch → thân (3), PCA9685 → sàn mạch (4) | Ø2.6 / Ø1.6 |
| M2.5 × 6 | 4 | sàn pin → cột | Ø3.1 / Ø2.1 |

Vít tâm phải xuyên 2 mm nhựa rồi mới tới trục servo nên vít kèm servo có thể ngắn: thử M2 × 8 với 1 trục trước.

## Lắp một chân
0. Dán ma_dui_sau vào đùi: chà nhám 2 mặt, keo 2 thành phần (PETG khó bám keo), cắm khấc vào hốc. Lắp thử vào gá hông để chỉnh thẳng rồi mới để khô.
1. Luồn đầu cắm + dây servo xuống lỗ lớn dưới đáy hốc trước, rồi ấn servo vào; bắt 2 vít M2 × 8 qua 2 tai. Thanh ngang cách thân servo 0.4 mm: dây bị cấn thì đừng ép.
2. Lồng đùi/cẳng, vít trục (đùi M3 × 6, gối M3 × 5) qua má sau: ren ăn vào gá hông/đùi, má xoay tự do trên lỗ Ø3.6. Chỉ vặn tới hết rơ, **không siết chết**.
3. Đặt servo về góc lắp, đặt càng vào hốc má trước (càng gối chếch 30° ra ngoài so với cẳng, đúng theo hốc), ấn má lên trục, bắt vít M3 má, vặn vít tâm.
4. Kẹp dây cắm hốc đỉnh vòm đùi + keo; mũi chân chụp vào cẳng + keo (khe 0.3/phía nên không tự bám). PETG trơn: dán thêm miếng cao su mỏng ở mũi.

## Lắp mạch
1. Bắt 4 servo xoay, đặt mạch sạc (nghiêng khoảng 15°, đưa cổng vào lỗ trước). Gỡ sạch support mặt đáy thân quanh 4 vành: chỗ này cách gá hông 0.3.
2. **Chỉnh điện áp ra của XL4015 trước**, rồi treo dưới san_mach: mặt hàn dán băng xốp 0.8, linh kiện quay xuống, 2 dây rút ≤ 4.8 mm.
3. ESP32 vào khung, PCA9685 bắt 4 vít M2 × 6 (hàng chân cắm quay ra ngoài), BMS lên 4 trụ, dán băng xốp.
4. Bắt san_mach vào thân, san_pin lên 4 cột; dán MPU6050 và MP1584 lên san_pin. Cắm 12 dây servo từ trên qua khe lớn.

## Ảnh tách rời — số chi tiết
1 than · 2 nap_vom · 3 san_mach · 4 san_pin · 5 mat_to · 6 mat_nho · 7/8 ga_hong T/P · 9/10 dui T/P · 11/12 ma_dui T/P · 13/14 cang_chan T/P · 15/16 ma_cang T/P · 17/18 dem_chan T/P · 19 kep_day · 20 ma_dui_sau

## Nghiệm thu
| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Không va chạm ngoài ý muốn | giao từng cặp chi tiết gần nhau, 7 tư thế; các mạch trong thân từng cặp | Đạt |
| Lỗ xoay trống, lỗ xiết có nhựa | đo nhựa quanh từng trục vít | Đạt (tai servo xoay và trục xoay ren sâu 2.7–3.1 mm, còn lại ≥ 3.6 mm) |
| Không vách mỏng < 0.8 | quét độ dày 14 loại file in | Đạt, trừ mục "Giới hạn" |
| 20 file in 1 khối, kín | kiểm lưới | Đạt |
| Đi trong lab | `viewer/test/nhen_test.ts` | Chạy hết, không ngã; servo có lúc chạm 100% tải |
| Khe ngang ≥ 0.3 trong thân và nắp | đẩy từng linh kiện lệch 0.29 ra 4 phía, 67 cặp | Đạt, trừ góc mạch sạc (0.25) |
| Khớp hông thoáng | xê gá hông ngang 0.9 | Không chạm (khe đứng với đáy thân 0.3) |
| Mạch sạc đưa vào được | dò đường lắp trên mặt cắt | Đạt, nghiêng 15° |
| Servo xoay không chạm sàn mạch | giao từng cặp | Đạt |
| In thử / linh kiện thật | — | **Chưa** (phản hồi in thử bản trước: khớp hông chật, thân cấn vòm nhỏ servo → đã sửa ở bản này) |

## Giới hạn đã biết
- Góc mạch sạc cách vách ngoài khoảng 0.25 mm: cấn thì giũa nhẹ góc bo.
- XL4015 nóng khi chạy, nằm sát sàn mạch: đừng bọc kín.
- Vỏ quanh cổng USB-C dày khoảng 0.4–0.5 mm (để cổng ra sát mặt ngoài); đầu hốc tay càng trên ga_hong khoảng 0.7 mm; đùi, cẳng và má cẳng có vài mép nhọn rất nhỏ; đáy hốc gối 1.9 mm.
- Nắp vòm chỉ xoay khóa, chưa có khấc giữ: có thể lỏng khi rung.
- Khối lượng cẳng trong lab là ước tính 22 g.
- Kích thước chân cho firmware (không đổi từ v1.4.0): trục đùi cách trục hông 24, đùi 68, gối → tâm mũi (13, −82) mm.

- **Firmware:** ~/Documents/code/robot-nhen-firmware (repo riêng; mạch: docs/mach.md)
