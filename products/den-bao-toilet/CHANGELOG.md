# CHANGELOG — den-bao-toilet

## [Chưa phát hành]

### Nháp — 2026-12-14 (nhánh `den-bao-toilet/nhap`)
Thiết kế đầu: PIR HC-SR501 + 2 LED + 4×AA, vỏ 2 phần lẫy bi, dán kính VHB.

**Chỉ tiêu nghiệm thu**
| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Chỉ phát hiện người bên trong | PIR đặt trong, kính chặn hồng ngoại xa (nguyên lý) | Đạt (lý thuyết, chưa thử thật) |
| Chỉ cảm biến, tiết kiệm nhất | Không MCU; chờ ~50–65 µA | Đạt (ước tính) |
| Kích thước linh kiện có nguồn | — | **Chưa**: GIẢ ĐỊNH, cần đo HC-SR501 + hộp pin |
| Không va chạm | giao đế/nắp/pin/PIR/LED = 0 (đế–nắp 0.015 mm³ = mặt tiếp xúc) | Đạt |
| Lắp/tháo được | lẫy bi ăn khớp 0.7, khe 0.1; thành nắp ε 0.36 %; khe nạy | Đạt |
| In được | 2 chi tiết kín, 1 khối; không support | Đạt (cầu 24 mm ở vách LED) |
| Thấy được | viewer (src), `work/lap_iso.png`, `mat_cat.png`, `tach_roi.png` | Đạt |
