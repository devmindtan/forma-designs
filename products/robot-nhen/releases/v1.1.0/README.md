# robot-nhen v1.1.0 — robot nhện 4 chân tự cân bằng (2026-12-22)

**Dùng bản này.** Chân tách thêm má trước → **không lắp lẫn với v1.0.x**. **Chưa in thử.** Servo SG90, hộp pin, lỗ mồi vít là GIẢ ĐỊNH; ESP32 D1 mini 39 × 30 theo số người dùng đo.

- `print/stl`, `print/3mf`: 18 file, đã xoay hướng in, mỗi file 1 khối (trái/phải riêng, in mỗi loại × 2).
- `cad/`: STEP từng chi tiết + `robot_nhen_lap_rap.step` / `robot_nhen_lap_rap.glb` (tư thế đứng, 49 node).
- `images/`: 01 lắp ráp iso · 02 bốn góc · 03 tách rời (số = danh sách dưới) · 04 tư thế nghỉ · 05 phía sau · 06 bên trong (bỏ nắp: mạch, pin) · 07 thân + nắp vòm lật · 09 một chân, má trước dịch ra theo trục · 10 hướng in tất cả chi tiết. (Render lại 2026-12-23 bằng `src/anh_phat_hanh.py`, hình học không đổi.)
- `source/`: `gen_nhen.py` (sinh `robot_nhen.forma`), `xuat_in.py` (file in), `tach_roi.py`.

## Mới so với v1.0.2
- **Má trước tách rời** ở đùi (`ma_dui`) và cẳng chân (`ma_cang`): càng U liền khối không ấn được lỗ then hoa vào trục servo. Má trước có moay-ơ then hoa, bắt vào cầu nối bằng **2 vít M2.5 × 12** (lỗ má Ø2.9, hốc đầu Ø5.2, lỗ mồi Ø2.1 sâu 10.5).
- In phẳng hơn: thân đùi/cẳng nằm trên má sau, má trước nằm trên mặt ngoài; treo đùi 1460 → 790 mm², má 37–53 mm². Chân phải nay lật gương sau khi xoay hướng in (v1.0.2 bị lật mặt, treo gấp đôi).
- Mạch chính **ESP32 WROOM D1 mini** 39 × 30 (USB-C nhô ~41): khung giữ in liền trên `san_mach`, khe 0.5/phía, cao 3, hở đầu USB-C + nút RST. Hàn dây thẳng vào lỗ chân.
- Sàn pin bắt cột bằng **M2.5 × 6** (vít người dùng có sẵn). M3 giữ cho 8 trục xoay càng U.

## Lắp một khớp càng U
1. Đặt servo vào hộp (đùi: servo gối; gá hông: servo đùi).
2. Lồng thân đùi/cẳng vào, má sau quanh vít M3 ở lưng servo.
3. Ấn má trước thẳng vào trục servo theo trục.
4. Vặn 2 vít M2.5 × 12 qua má trước vào đầu cầu nối.

## Vít
M2.5 × 12 × 16 · M2.5 × 6 × 4 · M3 × 10 × 8 (trục xoay) · vít M2 kèm SG90 (còi, tai servo) · vít cột mạch như v1.0.2.

## Ảnh tách rời — số chi tiết
1 than · 2 nap_vom · 3 san_mach · 4 san_pin · 5 mat_to · 6 mat_nho · 7/8 ga_hong T/P · 9/10 dui T/P · 11/12 ma_dui T/P · 13/14 cang_chan T/P · 15/16 ma_cang T/P · 17/18 dem_chan T/P (TPU)

## Nghiệm thu
| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Lắp được vào trục servo | Má trước ấn theo trục, không bị má sau chặn | Đạt |
| Không va chạm | Quét 7 tư thế (đứng, co, duỗi, xoay hông ±40, nhấc) | Đạt (0) |
| 18 file in 1 khối, kín | Tách thành phần STL | Đạt |
| Lắp ráp đủ | GLB `--scene` 49 node | Đạt |
| Linh kiện / in thử | — | Chưa (GIẢ ĐỊNH) |

- **Firmware:** ~/Documents/code/robot-nhen-firmware (repo riêng)
