# ke-camera-ban v1.0.0 — 2026-12-10

Kê webcam (ren 1/4"-20) kẹp mép bàn để quan sát máy in 3D; ống lồng chỉnh cao liên tục, đầu nghiêng ±90°.

## Chi tiết
| # | Chi tiết | SL |
|---|---|---|
| 1 | `kep` — kẹp C mép bàn (bàn 10–27 mm, thiết kế cho 19) | 1 |
| 2 | `ong` — ống ngoài 24×24 dài 150, vấu siết có tán M6 | 1 |
| 3 | `thanh` — thanh trong 16×16 dài 140, trượt trong ống | 1 |
| 4 | `dau` — đầu cắm thanh + 2 tai nghiêng | 1 |
| 5 | `de_cam` — tấm đỡ camera, lỗ 1/4" | 1 |
| 6 | `num` — núm vặn bu lông M8 (kẹp bàn) | 1 |
| 7 | `num6` — núm siết ống lồng (bu lông M6) | 1 |
| 8 | `dem` — đệm đầu bu lông M8 | 1 |

File in: `print/stl/`, `print/3mf/` (đã xoay hướng in). CAD: `cad/` (STEP từng chi tiết + lắp ráp STEP/GLB/OBJ).

## Vật tư mua thêm
- Bu lông M8×40 lục giác + 1 tán M8 (kẹp bàn).
- Bu lông M6×20 lục giác + 1 tán M6 (siết ống lồng).
- 3 bộ vít M3 + nylock: M3×25 ×2 (kẹp–ống, thanh–đầu), M3×30 + 2 long đền (trục nghiêng).
- Vít 1/4"-20 dài 3/8" (≈ 9.5 mm) — ốc chân máy ảnh.

## Thông số chính
- Chỉnh cao liên tục: nới núm 7, kéo thanh, siết lại. Tấm camera cao **~25–34 cm** trên mặt bàn (thanh giữ ≥ 40 mm trong ống).
- Ống 16.4 / thanh 16 (khe 0.2/phía); tiết diện vuông nên không tự xoay.
- Nghiêng ±90° không chạm. Xoay ngang: vặn camera trên vít 1/4", hoặc cắm đầu theo 4 hướng.

## In
- **PETG** (PLA được), lớp 0.2, 4 vách, infill ≥ 40 %, **không support**. Đặt như file: kẹp nằm biên dạng, ống/thanh nằm ngang (vấu siết hướng lên), đầu đứng, tấm camera úp mặt phẳng xuống.

## Lắp
1. Nhét tán M8 vào khe ngàm dưới kẹp; vặn bu lông M8 từ dưới qua tán, cắm núm (6) vào đầu bu lông, đặt đệm (8) lên đầu ren.
2. Nhét tán M6 vào khe vấu ống; vặn bu lông M6 (đầu cắm trong núm 7) vào tán.
3. Cắm ống vào ổ kẹp, vít M3×25 + nylock. Cắm thanh vào đầu, vít M3×25 + nylock. Luồn thanh vào ống.
4. Lồng lưỡi tấm camera giữa 2 tai, vít M3×30 + 2 long đền + nylock, siết vừa để tấm tự đứng.
5. Vít 1/4" từ dưới tấm lên, vặn camera vào. Kẹp mép bàn, siết núm M8.

## Tinh chỉnh (`source/ke_camera_ban.forma`)
| Muốn | Sửa |
|---|---|
| Cao/thấp hơn | chiều dài `ong` (150) và `thanh` (140) |
| Thanh lỏng/chật trong ống | lỗ `box(141, 16.4, 16.4)` ở `ong` |
| Bàn dày khác | toạ độ ngàm dưới trong `_pk` (y −43..−31) |

## Giới hạn đã biết
- **Chưa in thử.** Ren camera 1/4"-20 chưa có xác nhận chính thức của Rapoo — thử bằng ốc chân máy ảnh trước.
- Bu lông M6 ép trực tiếp vào thanh nhựa: siết quá tay để lại vết lõm.
- Ngàm kẹp ~12.5 MPa khi siết 300 N — siết tay vừa đủ, không dùng cờ lê.
