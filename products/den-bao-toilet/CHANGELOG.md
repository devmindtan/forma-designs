# CHANGELOG — den-bao-toilet

## [1.0.0] — 2026-12-14 (tạm chốt)

Vỏ tròn Ø94, khe sáng cung, khung PIR lật + móc lẫy, 4 pin AA (~5–9 tháng). Chưa in thử.

## Trước phát hành

### Nháp — 2026-12-14: thay pin không đụng dây
- PIR chuyển từ nắp sang **khung lật** bản lề trên đế (chốt filament Ø1.75); nắp thành vỏ rỗng. Kiểm: khung đóng/mở 110° không chạm đế, pin, LED.

### Nháp — 2026-12-14: gọn hơn Ø94, mặt trước bo cong + vát 45° (in không support)

### Nháp — 2026-12-14 (nhánh `den-bao-toilet/nhap`): vỏ tròn
- Vỏ **tròn Ø96 × 34** (kiểu đầu báo khói), 4 pin 2A. Khe sáng **hình cung** khoét thủng phía trên (đá 0.6 cũ che đèn).
- PIR nằm trước hộp pin, vòm nhô giữa mặt; viền nổi + rãnh tròn trang trí. Bản cũ: `archive/v0.1_hop-chu-nhat.forma`, `archive/v0.2_bat-giac.forma`.
- Kiểm: mọi cặp giao = 0; không lòi ngoài Ø96; 2 chi tiết kín 1 khối. Kích thước HC-SR501/hộp pin vẫn GIẢ ĐỊNH.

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
