# Kê bàn viết nghiêng (ke-ban-nghieng)

Kê bàn đặt lên bàn thấp, mặt viết A4 nghiêng 10° / 15° / 20° để đỡ cúi cổ. Mặt chia 4 mảnh để in trên Ender-3 V3 SE (220 × 220), ráp bằng mộng đuôi én + bu-long.

- **Phiên bản hiện hành:** _(chưa phát hành)_ — nháp v0.1
- **Trạng thái:** đang thiết kế
- **Mã nguồn đang làm:** [src/ke_ban_nghieng.forma](src/ke_ban_nghieng.forma) · sinh bởi [src/gen_ke_ban.py](src/gen_ke_ban.py) (`python3 -I src/gen_ke_ban.py [góc]`, ghi luôn `work/in/*.forma` từng chi tiết ở tư thế in)
- **Lịch sử:** [CHANGELOG.md](CHANGELOG.md)

## Chi tiết

| Chi tiết | SL | Kích thước in | Ghi chú |
|---|---|---|---|
| Mảnh mặt trước trái / phải | 2 | 168 × 133 × 20 | có mộng đuôi én; úp mặt viết xuống bàn in |
| Mảnh mặt sau trái / phải | 2 | 168 × 125 × 20 | |
| Gờ chặn giấy + máng bút trái / phải | 2 | 160 × 32 × 22 | vách trong 45°, in không support |
| Giá đỡ trái / phải | 2 | 197 × 87 × 8 | rãnh trước chữ U + 3 rãnh nấc góc phía sau |

Vật tư: 4 bu-long M5 × 25 + đai ốc khóa (chốt), 8 bu-long M4 × 16 + đai ốc (ghép mảnh), 4 vít M3 × 10 + đai ốc (gờ).
Nhựa: ~450–550 g PETG (thể tích đặc ~590 cm³).

## Thông số chính

| | |
|---|---|
| Mặt viết | 320 × 250, tấm dày 3 + lưới gân sâu 20 |
| Góc | 10° / 15° / 20°; mép trước cao ~35 mm so với mặt bàn |
| Ghép mảnh | 2 mộng đuôi én mỗi đường ghép (khe hở 0.2) + bu-long M4 qua gân |
| Đổi góc | nhấc mép sau, kéo mặt ra trước ~10 mm (rãnh trước cho phép 16), thả chốt sau vào nấc khác |

## Tính toán

| | |
|---|---|
| Tải 100 N đè giữa nhịp (329 giữa hai giá) | σ đáy gân 4.2 MPa; võng ~1.2 mm |
| Đường ghép giữa nhịp | 4 bu-long M4 chịu ~180 N kéo mỗi con |
| Đường đi chốt khi đổi góc | khe hở nhỏ nhất với mặt cột 2.8 mm |

## Việc tiếp theo

- [ ] In thử 1 mảnh mặt + 1 giá để thử khớp mộng đuôi én và rãnh chốt
- [ ] Đo chiều cao bàn/ghế thực tế nếu cần góc khác
