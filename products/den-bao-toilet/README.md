# den-bao-toilet — đèn báo có người cho toilet cửa kính mờ

Dán mặt **trong** kính cửa. Có người bên trong → đèn sáng, xuyên kính mờ thành mảng sáng cho người bên ngoài thấy.
Tự động hoàn toàn bằng cảm biến, không nút, tối ưu tiết kiệm pin.

**Trạng thái:** nháp — chưa phát hành, chưa in thử. Kích thước linh kiện là **GIẢ ĐỊNH** (xem dưới).

## Nguyên lý
- **Cảm biến PIR HC-SR501** (không vi điều khiển → ít tốn điện nhất). Kính chặn hồng ngoại xa nên PIR đặt bên trong
  **chỉ thấy người bên trong**, không bị người đi ngoài kích.
- Chế độ giữ lại (jumper H), chỉnh thời gian giữ ~3–5 phút; mỗi cử động nhỏ lại gia hạn.
- OUT → MOSFET AO3400 → 2 LED 5 mm trắng ấm (tổng ~5 mA) chiếu vào kính.
- 4 pin AA (6 V). Chờ ~50–65 µA → nhiều năm; sáng 2 h/ngày → **ước tính ~6–8 tháng/bộ pin**.

## Chi tiết (số khớp `work/tach_roi.png`)
| # | Chi tiết | SL | Nguồn |
|---|---|---|---|
| 1 | `de` — đĩa dán kính Ø94, khe sáng hình cung khoét thủng, buồng đèn, khung pin | 1 | in |
| 2 | `nap` — vỏ tròn Ø94 × 34, thân bo cong chuyển vát 45° ra mặt trước, viền nổi quanh vòm PIR, 4 cột ép PCB, 5 lẫy bi | 1 | in |
| 2b | `khung_pir` — khung lật giữ cảm biến PIR, xoay trên chốt filament Ø1.75 | 1 | in |
| 3 | Hộp pin 4×AA (4 viên pin 2A) nằm phẳng 2×2 | 1 | mua |
| 4 | HC-SR501 | 1 | mua |
| 5 | LED 5 mm trắng ấm | 2 | mua |
| — | MOSFET AO3400 (hoặc 2N7000), điện trở ~680 Ω × 2, băng keo VHB | | mua |

## Kích thước giả định (cần đo khi có hàng)
HC-SR501: mạch 32×24, vòm Ø23 cao ~12, linh kiện mặt sau ≤ 8. Hộp pin 4×AA: 63×58×15.

## Lắp
1. Cắm 2 LED vào lỗ vách buồng đèn (vành chặn phía trong), hàn dây.
2. Đặt hộp pin vào khung, PIR lên 4 trụ (vòm hướng ra ngoài).
3. Ấn nắp xuống tới khi 4 lẫy bi tách. Thay pin: nạy ở khe cạnh dưới.
4. Dán đế lên kính bằng VHB quanh cửa sổ đèn, vòm PIR hướng vào trong phòng.

## In
- `work/in/stl|3mf/`. Đế nằm phẳng (mặt dán xuống bàn); nắp úp mặt trước xuống. Không support.
- Vách giữ LED là cầu 24 mm — in quạt mạnh.

## Thay pin (dây không bị kéo)
Mọi linh kiện gắn trên **đế** (dán kính); nắp chỉ là vỏ rỗng.
1. Nạy nắp ở khe cạnh dưới, nhấc ra — không có dây nào nối với nắp.
2. Đẩy dầm móc lẫy bên phải ra ngoài, lật khung PIR lên (bản lề bên trái, ~110°) — dây PIR chỉ gập ở bản lề.
3. Thay 4 pin 2A, ấn khung xuống tới khi móc lẫy "tách", đậy nắp (4 cột nắp ép PCB giữ chặt).
