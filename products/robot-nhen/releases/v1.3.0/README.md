# robot-nhen v1.3.0 — robot nhện 4 chân tự cân bằng (2026-12-23)

**Dùng bản này.** Khớp bắt **càng servo SG90 có sẵn** thay trục then hoa in liền (in ra Ø4.9, không lắp được). In toàn bộ **PETG**, mọi lắp ghép khe **≥ 0.3 mm/phía**. **Không lắp lẫn** chân, thân, sàn với v1.2.0 (nắp vòm, mắt lắp lẫn được). **Chưa in thử.** Kích thước SG90, BMS, XL4015, MP1584, công tắc, hộp pin là GIẢ ĐỊNH; càng servo (dài 21.5, moay-ơ Ø7.5 cao 7.5, đầu Ø5, tay cách đáy 2), ESP32 D1 mini 39 × 30, mạch sạc 37 × 18 theo số người dùng / trang bán.

- `print/stl`, `print/3mf`: 19 file, đã xoay hướng in, mỗi file 1 khối (trái/phải in mỗi loại × 2; `kep_day` × 4).
- `cad/`: STEP từng chi tiết + `robot_nhen_lap_rap.step` / `robot_nhen_lap_rap.glb` (tư thế đứng, 77 node gồm càng servo, vít M3, kẹp dây).
- `images/`: 01 lắp ráp · 02 bốn góc · 03 tách rời (số = danh sách dưới) · 04 nằm nghỉ · 05 phía sau (sạc + công tắc) · 06 bên trong bỏ nắp · 07 nắp lật (khóa xoay) · 08 cắt qua mạch sạc · 09 một chân tách khớp · 10 hướng in.
- `source/`: `gen_nhen.py`, `robot_nhen.forma`, `xuat_in.py`, `tach_roi.py`, `anh_phat_hanh.py`.

## Mới so với v1.2.0
- **Càng servo có sẵn** ở 3 khớp: gá hông, má đùi, má cẳng có mặt phẳng + hốc tay càng (+0.4), 2 lỗ mồi vít càng, lỗ Ø8.2 cho moay-ơ + vặn vít tâm. Vành khớp hông nới R20.6 (côn 45° dưới vành, in không support).
- **Má bắt cầu nối bằng 1 vít M3** + gờ bầu dục chống xoay; đầu vít M3 trục phụ chìm trong má sau.
- **Dây SG90 ra đầu gần trục**: rãnh luồn 9.5 × 4.5 khi nhét servo (lọt đầu cắm); dây servo đùi thoát lên mặt trên gá hông, đi khuất dưới thân (đáy gá hông không nhô gì, nằm nghỉ không cấn).
- **Kẹp dây in rời** (đỉnh vòm đùi, cắm hốc + keo) thay khuyên vòm in liền.
- **Lỗ dây**: sàn mạch 8 lỗ R42, sàn pin 8 lỗ mép; lấp các lỗ bị linh kiện che.

## Vít
| Vít | SL | Chỗ |
|---|---|---|
| M3 × 6 | 4 | trục phụ khớp đùi (đầu chìm) |
| M3 × 10 | 4 | trục phụ khớp gối (đầu chìm) |
| M3 × 12 | 4 | má đùi → cầu nối |
| M3 × 16 | 4 | má cẳng → cầu nối |
| M2 × 8 | 28 | tai servo (24), cột mạch (4) |
| M2.5 × 6 | 4 | sàn pin → cột |
| vít càng đi kèm servo | 2/càng + vít tâm | càng → chi tiết, càng → trục |

## Lắp một chân
1. Servo vào hộp (dây + đầu cắm theo rãnh luồn ở đầu gần trục), vít M2 qua tai.
2. Lồng thân đùi/cẳng, vít M3 qua má sau (đầu chìm, không siết chết).
3. Bắt càng servo vào hốc càng của má trước (2 vít nhỏ), đặt servo về góc lắp, ấn má lên trục, ăn gờ chống xoay, vít M3 má vào cầu nối, vặn vít tâm qua lỗ Ø8.2.
4. Kẹp dây cắm hốc đỉnh vòm đùi + nhỏ keo; đệm chân chụp mũi + keo.

## Ảnh tách rời — số chi tiết
1 than · 2 nap_vom · 3 san_mach · 4 san_pin · 5 mat_to · 6 mat_nho · 7/8 ga_hong T/P · 9/10 dui T/P · 11/12 ma_dui T/P · 13/14 cang_chan T/P · 15/16 ma_cang T/P · 17/18 dem_chan T/P · 19 kep_day

## Nghiệm thu
| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Không va chạm | giao từng cặp, 8 tư thế (đứng, nằm nghỉ, co, duỗi, xoay hông ±40, nhấc); càng–trục servo là cắm có chủ ý | Đạt |
| 19 file in 1 khối, kín | kiểm lưới | Đạt |
| Khe hở lắp ghép | rà từng mối ghép | Đạt (≥ 0.3/phía; lỗ mồi vít tự ren nhỏ có chủ ý) |
| Vít không đâm servo | vít vẽ trong mô hình, kiểm giao | Đạt |
| Lắp ráp đủ | GLB `--scene` 77 node | Đạt |
| In thử / linh kiện thật | — | Chưa (GIẢ ĐỊNH) |

- **Firmware:** ~/Documents/code/robot-nhen-firmware (repo riêng; mạch: docs/mach.md)
