# Vỏ Pi 4 nhôm (mini PC) — v1.0.0 (2026-12-14)

Vỏ in bọc ngoài hộp nhôm Raspberry Pi 4 có 2 quạt: chống bụi, giấu dây quạt, dáng mini PC. Chưa in thử.

## Chi tiết (số khớp `images/04_tach_roi.png`)
| # | Chi tiết | SL | File in |
|---|---|---|---|
| 1 | `de` — đế 96×64, gờ định vị ôm hộp nhôm (khe 0.2), 4 lỗ M2.5 | 1 | `print/*/de` |
| 2 | `nap` — nắp 96×64×37, khe gió mái + cạnh GPIO, cửa cổng | 1 | `print/*/nap` (đã úp mái xuống) |

## Vật tư
- 4 vít M2.5 đầu bằng, dài hơn vít gốc của hộp nhôm ~3 mm.

## In
- PLA/PETG, lớp 0.2, 3 viền, infill 15 %. Đế nằm phẳng; nắp úp mái xuống bàn, không support.

## Lắp
1. Tháo 4 vít đáy hộp nhôm, đặt hộp lên đế (gờ định vị), bắt lại bằng vít dài hơn từ dưới đế.
2. Cắm dây quạt vào GPIO, xếp dây nằm trên hộp.
3. Ấn nắp xuống tới khi 2 lẫy cạnh dài "tách". Tháo: kéo mạnh nắp lên (góc giữ ~60°).

## Thông số kỹ thuật
- Hộp nhôm 88(87 đo thật) × 56 × 24; khoảng trống 8 mm trên hộp cho dây quạt.
- Lẫy: 2 gai dài 40, ăn khớp 0.8, vào 30°, giữ ~60°; thành nắp uốn ε 0.25 %.
- Lỗ vít đáy theo số đo thật: cách 58 theo chiều dài (x 7.5/65.5, rãnh ±0.75); chiều rộng 49 theo chuẩn Pi.
- Mái 18 khe 2×40, cạnh GPIO 15 khe 2×10.

## Tinh chỉnh
| Hiện tượng | Sửa |
|---|---|
| Nắp quá chặt / không vào | giảm ăn khớp lẫy 0.8 → 0.6 |
| Nắp lỏng | tăng ăn khớp lên 1.0 |
| Cổng bị che | cửa cổng theo vị trí chuẩn Pi 4 (chưa đo) — báo lại để nới |

## Giới hạn đã biết
- Vị trí cổng và khoảng lỗ 49 theo chiều rộng là giả định chuẩn Pi 4, chưa đo trên hộp thật.
- Chưa in thử.
