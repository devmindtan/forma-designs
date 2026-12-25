# robot-nhen v1.5.0 — robot nhện 4 chân tự cân bằng (2026-12-25)

**Má sau của đùi tách thành miếng riêng**, có khấc, dán keo, để dễ in. In toàn bộ **PETG**, khe lắp ghép **≥ 0.3 mm/phía**. **Bản này chưa in thử.**

**Đo trước khi in cả bộ:**
1. Càng gắn trên servo: từ mặt trên thân servo (không tính cục tròn nhô lên) tới đỉnh càng. Thiết kế dùng **9.5 mm**, ước từ ảnh theo thân servo 22.7 nên có thể thật ra gần 10. Sai số này ảnh hưởng ga_hong, ma_dui, ma_cang → đo trước khi in 3 món này; in thử 1 chân trước.
2. PCA9685 khi đã cắm dây servo: chỗ trống giữa sàn mạch và sàn pin là **15.6 mm**. Chân cắm thẳng đứng có thể cần khoảng 20 mm (ước tính) → sàn pin không đặt xuống được.
3. XL4015: đang chừa 54 × 23 × 14.

- `print/stl`, `print/3mf`: 20 file, đã xoay hướng in, đơn vị mm, mỗi file 1 khối (`_trai`/`_phai` in mỗi loại × 2; `mat_to`, `mat_nho` × 2; `kep_day` × 4; `ma_dui_sau` × 4, dùng chung trái và phải).
- `cad/`: STEP từng chi tiết + `robot_nhen_lap_rap.step` / `.glb` (tư thế đứng).
- `images/`: 01 lắp ráp · 02 bốn góc · 03 tách rời (số = danh sách dưới) · 04 nằm nghỉ · 05 phía sau · 06 bên trong · 07 nắp lật · 08 cắt qua mạch sạc · 09 một chân tách khớp · 10 hướng in · 11 cẳng chân · 12 thanh bắt vít tai servo · 13 cắt qua trục gối.
- `source/`: `gen_nhen.py`, `robot_nhen.forma`, `xuat_in.py`, `tach_roi.py`, `anh_phat_hanh.py`.

## Mới so với v1.4.2
Thay `dui_trai` / `dui_phai` bằng đùi mới + **ma_dui_sau** (4 cái). Các file khác không đổi hình; đùi liền khối của v1.4.2 đã in vẫn dùng được.
- **ma_dui_sau**: in nằm, khấc hướng lên, không support. Khấc bầu dục 5.2 × 10.2 cao 4, hốc trong đùi sâu 4.4, khe 0.3/phía. Không cần ốc nối.
- **dui**: in úp miệng hốc servo xuống bàn, nằm phẳng; chỉ còn support trong hốc servo.
- Từ v1.4.1 trở về trước: phải in lại thêm ga_hong và san_mach (hốc servo sâu hơn, xem v1.4.2).

## Vít
| Vít | SL | Chỗ | Lỗ rộng / lỗ ăn ren |
|---|---|---|---|
| M3 × 6 | 4 | trục **xoay** sau của đùi | má xoay Ø3.6 / Ø2.6 |
| M3 × 5 | 4 | trục **xoay** sau của gối (M3 × 6 thì kê 1 vòng đệm M3) | má xoay Ø3.6 / Ø2.6 |
| M3 × 12 | 4 | má đùi → cầu nối | Ø3.6 / Ø2.5 |
| M3 × 16 | 4 | má cẳng → cẳng | Ø3.6 / Ø2.5 |
| M2 × 8 | 28 | tai servo đùi + gối (16), vít tâm càng (12) | — / Ø1.6; vít tâm lỗ Ø2.6 |
| M2 × 6 | 11 | tai servo xoay (8), sàn mạch → thân (3) | Ø2.6 / Ø1.6 |
| M2.5 × 6 | 4 | sàn pin → cột | Ø3.1 / Ø2.1 |

Vít tâm phải xuyên 2 mm nhựa rồi mới tới trục servo nên vít kèm servo có thể ngắn: thử M2 × 8 với 1 trục trước.

## Lắp một chân
0. Dán ma_dui_sau vào đùi: chà nhám 2 mặt, keo 2 thành phần (PETG khó bám keo), cắm khấc vào hốc. Lắp thử vào gá hông để chỉnh thẳng rồi mới để khô.
1. Luồn đầu cắm + dây servo xuống lỗ lớn dưới đáy hốc trước, rồi ấn servo vào; bắt 2 vít M2 × 8 qua 2 tai. Thanh ngang cách thân servo 0.4 mm: dây bị cấn thì đừng ép.
2. Lồng đùi/cẳng, vít trục (đùi M3 × 6, gối M3 × 5) qua má sau: ren ăn vào gá hông/đùi, má xoay tự do trên lỗ Ø3.6. Chỉ vặn tới hết rơ, **không siết chết**.
3. Đặt servo về góc lắp, đặt càng vào hốc má trước (càng gối chếch 30° ra ngoài so với cẳng, đúng theo hốc), ấn má lên trục, bắt vít M3 má, vặn vít tâm.
4. Kẹp dây cắm hốc đỉnh vòm đùi + keo; mũi chân chụp vào cẳng + keo (khe 0.3/phía nên không tự bám). PETG trơn: dán thêm miếng cao su mỏng ở mũi.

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
| Đùi dán xong giống đùi v1.4.2 | trừ khối hai bản | Đạt (chỉ khác khe quanh khấc) |
| Servo xoay không chạm sàn mạch | giao từng cặp | Đạt |
| In thử / linh kiện thật | — | **Chưa** (bản v1.4.1 đã thử đùi: servo nhô khoảng 2 mm) |

## Giới hạn đã biết
- Vỏ quanh cổng USB-C dày khoảng 0.4–0.5 mm (để cổng ra sát mặt ngoài); đầu hốc tay càng trên ga_hong khoảng 0.7 mm; đùi, cẳng và má cẳng có vài mép nhọn rất nhỏ; đáy hốc gối 1.9 mm.
- Nắp vòm chỉ xoay khóa, chưa có khấc giữ: có thể lỏng khi rung.
- Khối lượng cẳng trong lab là ước tính 22 g.
- Kích thước chân cho firmware (không đổi từ v1.4.0): trục đùi cách trục hông 24, đùi 68, gối → tâm mũi (13, −82) mm.

- **Firmware:** ~/Documents/code/robot-nhen-firmware (repo riêng; mạch: docs/mach.md)
