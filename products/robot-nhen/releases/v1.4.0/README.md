# robot-nhen v1.4.0 — robot nhện 4 chân tự cân bằng (2026-12-23)

**Dùng bản này.** Cẳng chân mới liền khối, đùi dài hơn, servo bắt đủ 2 tai, sửa 2 lỗi vít khớp gối của v1.3.0. In toàn bộ **PETG**, khe lắp ghép **≥ 0.3 mm/phía**. **Không lắp lẫn** thân, sàn mạch, gá hông, đùi, má đùi, cẳng, má cẳng, đệm chân với v1.3.0. **Chưa in thử.**

- `print/stl`, `print/3mf`: 19 file, đã xoay hướng in, đơn vị mm, mỗi file 1 khối (`_trai`/`_phai` in mỗi loại × 2; `mat_to`, `mat_nho` × 2; `kep_day` × 4).
- `cad/`: STEP từng chi tiết + `robot_nhen_lap_rap.step` / `.glb` (tư thế đứng).
- `images/`: 01 lắp ráp · 02 bốn góc · 03 tách rời (số = danh sách dưới) · 04 nằm nghỉ · 05 phía sau · 06 bên trong · 07 nắp lật · 08 cắt qua mạch sạc · 09 một chân tách khớp · 10 hướng in · 11 cẳng chân · 12 thanh bắt vít tai servo · 13 cắt qua trục gối.
- `source/`: `gen_nhen.py`, `robot_nhen.forma`, `xuat_in.py`, `tach_roi.py`, `anh_phat_hanh.py`.

## Mới so với v1.3.0
- **Cẳng chân** liền khối, viền một nét cong từ gối xuống mũi, hốc servo khoét vào trong; gối gập tới 80°. Mũi chân (`dem_chan`) liền dáng thay đệm tròn.
- **Gá hông gọn, đùi dài**: servo đùi lật ngược, trục đùi cách trục hông 24 mm (trước 28), đùi 68 mm (trước 60).
- **Thanh ngang bắt vít tai servo phía ngoài** ở gá hông và đùi (v1.3.0 tai này không có nhựa để bắt).
- **Khớp gối**: lỗ má cẳng Ø3.6 thông hết, vít trục M3 × 6 (M3 × 10 của v1.3.0 đâm lưng servo).
- **Càng servo**: hốc theo tay càng dày 2, khóa bằng vít tâm, bỏ 2 lỗ vít nhỏ.
- **Thân**: servo xoay bắt vít vào đế, sàn mạch bắt 3 vít M2 xuống gờ đỡ, lỗ công tắc 19.1 × 6.9 theo bản vẽ NSX, hộp pin 73.2 × 40.5 × 20, 3 lỗ dây đáy thân.

## Vít
| Vít | SL | Chỗ |
|---|---|---|
| M3 × 6 | 8 | trục xoay sau: đùi 4, gối 4 (đầu chìm) |
| M3 × 12 | 4 | má đùi → cầu nối |
| M3 × 16 | 4 | má cẳng → cẳng |
| M2 × 8 | 20 | tai servo đùi + gối (16), cột mạch (4) |
| M2 × 6 | 11 | tai servo xoay (8), sàn mạch → thân (3) |
| M2.5 × 6 | 4 | sàn pin → cột |
| vít tâm đi kèm servo | 12 | càng → trục servo |

## Lắp một chân
1. Luồn đầu cắm + dây servo xuống lỗ lớn dưới đáy hốc trước, rồi ấn servo vào; bắt 2 vít M2 × 8 qua 2 tai. Thanh ngang cách thân servo 0.4 mm: dây bị cấn thì đừng ép.
2. Lồng đùi/cẳng, vít M3 × 6 qua má sau: ren ăn vào gá hông/đùi, má xoay tự do trên lỗ Ø3.6. Chỉ vặn tới hết rơ, **không siết chết**.
3. Đặt servo về góc lắp, đặt càng vào hốc má trước (càng gối chếch 30° ra ngoài so với cẳng, đúng theo hốc), ấn má lên trục, bắt vít M3 má, vặn vít tâm.
4. Kẹp dây cắm hốc đỉnh vòm đùi + keo; mũi chân chụp vào cẳng + keo (khe 0.3/phía nên không tự bám). PETG trơn: dán thêm miếng cao su mỏng ở mũi.

## Ảnh tách rời — số chi tiết
1 than · 2 nap_vom · 3 san_mach · 4 san_pin · 5 mat_to · 6 mat_nho · 7/8 ga_hong T/P · 9/10 dui T/P · 11/12 ma_dui T/P · 13/14 cang_chan T/P · 15/16 ma_cang T/P · 17/18 dem_chan T/P · 19 kep_day

## Nghiệm thu
| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Không va chạm | giao từng cặp, 7 tư thế; chỉ còn càng–trục servo và vít ăn ren/qua tai servo (cố ý) | Đạt |
| Biên độ gối (đùi −30°) | quét −100..90° | Đạt tới 80°; 85° chạm gá hông |
| Biên độ đùi | quét −100..80° | Đạt −80..80°; −90° chạm thân |
| Tai servo đùi, gối có nhựa bắt vít | thể tích nhựa quanh vít | Đạt (4 lỗ, ≥ 94%) |
| Vít trục không đâm servo | vít trong mô hình, kiểm giao | Đạt |
| 19 file in 1 khối, kín | kiểm lưới | Đạt |
| Đi trong lab (phẳng, dốc, bậc, cầu thang) | `viewer/test/nhen_test.ts` | Chạy hết; servo có lúc chạm 100% tải |
| In thử / linh kiện thật | — | **Chưa** |

## Giới hạn đã biết
- SG90, BMS, XL4015, MP1584 là kích thước GIẢ ĐỊNH; đầu vít tâm chưa đo (lỗ Ø5.4). Nên in thử **1 chân** trước.
- Khối lượng cẳng trong lab là ước tính 22 g.
- Firmware cần kích thước chân mới: trục đùi cách trục hông 24, đùi 68, gối → tâm mũi (13, −82) mm.

- **Firmware:** ~/Documents/code/robot-nhen-firmware (repo riêng; mạch: docs/mach.md)
