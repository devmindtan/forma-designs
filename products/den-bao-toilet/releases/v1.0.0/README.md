# Đèn báo có người toilet — v1.0.0 (2026-12-14, tạm chốt)

Dán mặt **trong** cửa kính mờ. Có người bên trong → 2 LED sáng, xuyên kính thành **vạch sáng hình cung** cho người bên ngoài thấy.
Tự động hoàn toàn bằng cảm biến PIR (kính chặn hồng ngoại → chỉ thấy người bên trong). Vỏ tròn Ø94 × 34.
**Chưa in thử; kích thước HC-SR501 và hộp pin là GIẢ ĐỊNH.**

## Chi tiết (số khớp `images/07_tach_roi.png`)
| # | Chi tiết | SL | Nguồn |
|---|---|---|---|
| 1 | `de` — đĩa dán kính Ø94, khe sáng cung khoét thủng, buồng LED, khung pin, bản lề + móc lẫy khung PIR | 1 | in |
| 2 | `nap` — vỏ rỗng Ø94, thân bo cong + vát 45°, 4 cột ép PCB, 5 lẫy bi, khe nạy | 1 | in |
| 3 | `khung_pir` — khung lật giữ HC-SR501 | 1 | in |
| 4 | Hộp pin 4×AA (4 viên pin 2A) 2×2, 63×58×15 | 1 | mua |
| 5 | Cảm biến PIR HC-SR501 | 1 | mua |
| 6 | LED 5 mm trắng ấm | 2 | mua |
| — | MOSFET AO3400 (hoặc 2N7000), điện trở ~680 Ω ×2, băng keo VHB 1 mm, 1 đoạn sợi nhựa 1.75 làm chốt bản lề | | mua |

## Mạch
Pin 6 V → HC-SR501 (jumper **H** giữ lại, chiết áp thời gian ~3–5 phút, độ nhạy tối đa) → OUT vào cổng MOSFET →
2 LED (mỗi LED nối tiếp ~680 Ω, ~2.5 mA) → GND. Không vi điều khiển.

## Thời lượng pin (ước tính)
Pin kiềm AA ~2500 mAh; HC-SR501 cần ≥ 4.5 V → dùng được ~75 % ≈ 1900 mAh.
Chờ ~65 µA ≈ 1.6 mAh/ngày; đèn sáng 5 mA.

| Toilet có người / ngày | Tiêu thụ / ngày | Thời gian thay pin |
|---|---|---|
| 1 giờ | ~6.6 mAh | **~9 tháng** |
| 2 giờ | ~11.6 mAh | **~5–6 tháng** |
| 3 giờ | ~16.6 mAh | **~4 tháng** |

Kéo dài: giảm dòng LED (điện trở 1 kΩ), rút thời gian giữ sáng, dùng pin lithium AA (~3000 mAh).

## In
PLA, lớp 0.2, 3 viền. Đế nằm phẳng; nắp úp mặt trước xuống (vát 45° → không support); khung nằm phẳng.

## Lắp
1. Cắm 2 LED vào vách buồng đèn, đặt hộp pin, hàn mạch.
2. Gắn HC-SR501 vào khung (ấn vào rãnh), luồn chốt filament qua bản lề, ấn khung xuống tới khi móc lẫy "tách".
3. Đậy nắp (5 lẫy bi). Dán đế lên kính bằng VHB quanh khe sáng.

## Thay pin
Nạy nắp ở khe cạnh dưới (nắp không có dây) → đẩy dầm lẫy bên phải ra, lật khung PIR lên → thay pin → ấn khung, đậy nắp.

## Giới hạn đã biết
- Kích thước HC-SR501 (32×24, vòm Ø23) và hộp pin 4×AA (63×58×15) chưa đo.
- Người ngồi yên hoàn toàn > thời gian giữ → đèn có thể tắt; tăng thời gian giữ nếu gặp.
- Kính mờ có mặt nhám phía trong → VHB bám kém, dùng loại dày 1–1.1 mm.
