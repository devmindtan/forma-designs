# robot-nhen v1.2.0 — robot nhện 4 chân tự cân bằng (2026-12-23)

**Dùng bản này.** Thêm sạc USB-C, công tắc, nắp khóa xoay; in toàn bộ **PETG**. Thân/nắp/sàn **không lắp lẫn với v1.1.0**. **Chưa in thử.** Kích thước SG90, hộp pin, BMS, XL4015, MP1584, công tắc, chiều cao mạch sạc là GIẢ ĐỊNH; ESP32 D1 mini 39 × 30 và mạch sạc 37 × 18 theo số người dùng / trang bán.

- `print/stl`, `print/3mf`: 18 file, đã xoay hướng in, mỗi file 1 khối (trái/phải riêng, in mỗi loại × 2).
- `cad/`: STEP từng chi tiết + `robot_nhen_lap_rap.step` / `robot_nhen_lap_rap.glb` (tư thế đứng, 53 node).
- `images/`: 01 lắp ráp iso · 02 bốn góc · 03 tách rời (số = danh sách dưới) · 04 tư thế nghỉ · 05 phía sau (cổng sạc + công tắc) · 06 bên trong khi bỏ nắp · 07 thân + nắp lật (vấu/rãnh khóa) · 08 cắt qua mạch sạc · 09 một chân, má trước dịch ra theo trục · 10 hướng in tất cả chi tiết.
- `source/`: `gen_nhen.py` (sinh `robot_nhen.forma`), `xuat_in.py`, `tach_roi.py`, `anh_phat_hanh.py`.

## Mới so với v1.1.0
- **Nắp vòm khóa xoay**: úp lệch 15° ngược chiều kim đồng hồ cho 3 vấu lọt 3 rãnh dọc trên miệng thân, ấn xuống, xoay 15° thuận chiều là khóa. Thêm 3 gờ đỡ sàn mạch.
- **Sạc + công tắc**: cổng USB-C bằng mặt ngoài thân ở phía sau (lỗ bầu dục = cổng + 0.3), mạch sạc đỡ bằng 2 ray + 1 khối có gờ chặn lực cắm. Công tắc bập bênh 6 A cạnh cổng (lỗ 13 × 8.7, tâm cao 16.8).
- **Nguồn đủ theo mạch firmware**: XL4015 trên sàn pin (kê 3 mm), BMS 2S + MP1584 dán lên nắp hộp pin.
- Má trước cẳng: bỏ gờ lưỡi liềm, nối moay-ơ bằng trụ Ø11.

## Lắp ráp (tóm tắt — đủ ở README sản phẩm)
1. Servo xoay vào hốc đáy thân. Mạch sạc đặt lên ray, đẩy cổng ra lỗ sau, dán keo 2 mặt. Công tắc ấn vào lỗ từ ngoài.
2. Mỗi chân: servo vào hộp, lồng thân đùi/cẳng (má sau quanh vít M3), ấn má trước vào trục servo, 2 vít M2.5 × 12 vào cầu nối.
3. Sàn mạch lên 3 gờ đỡ (khía mép trùng rãnh khóa); sàn pin lên 4 cột (M2.5 × 6); hộp pin + XL4015 + BMS + MP1584.
4. Úp nắp, xoay khóa.

## Ảnh tách rời — số chi tiết
1 than · 2 nap_vom · 3 san_mach · 4 san_pin · 5 mat_to · 6 mat_nho · 7/8 ga_hong T/P · 9/10 dui T/P · 11/12 ma_dui T/P · 13/14 cang_chan T/P · 15/16 ma_cang T/P · 17/18 dem_chan T/P

## Nghiệm thu
| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Không va chạm chân | Quét 7 tư thế (đứng, co, duỗi, xoay hông ±40, nhấc) | Đạt (0) |
| Linh kiện trong thân không chạm | Giao 40 cặp (mạch, pin, nguồn, công tắc, servo) | Đạt (0) |
| Nắp lắp/khóa được | Giao ở 0°, −7.5°, −15°, nhấc 3 mm | Đạt (0) |
| 18 file in 1 khối, kín | Tách thành phần STL | Đạt |
| Lắp ráp đủ | GLB `--scene` 53 node | Đạt |
| Linh kiện thật / in thử | — | Chưa (GIẢ ĐỊNH) |

- **Firmware:** ~/Documents/code/robot-nhen-firmware (repo riêng; mạch: docs/mach.md — cần thêm mạch sạc vào sơ đồ)
