# Kê bàn viết nghiêng (ke-ban-nghieng)

Kê bàn đặt lên bàn thấp, mặt viết A4 nghiêng 10° / 15° / 20° để đỡ cúi cổ. Mặt viết **phẳng hoàn toàn** (chỉ có gờ chặn giấy 4 mm bo tròn ở mép dưới), mọi chân đỡ nằm bên dưới. Mặt chia 4 mảnh để in trên Ender-3 V3 SE (220 × 220), ráp bằng mộng đuôi én + bu-long.

- **Phiên bản hiện hành:** _(chưa phát hành)_ — nháp v0.2
- **Trạng thái:** đang thiết kế
- **Mã nguồn đang làm:** [src/ke_ban_nghieng.forma](src/ke_ban_nghieng.forma) · sinh bởi [src/gen_ke_ban.py](src/gen_ke_ban.py) (`python3 -I src/gen_ke_ban.py [góc]`, ghi luôn `work/in/*.forma` từng chi tiết ở tư thế in)
- **Lịch sử:** [CHANGELOG.md](CHANGELOG.md)

## Chi tiết (12 cái in)

| Chi tiết | SL | Kích thước in | Ghi chú |
|---|---|---|---|
| Mảnh mặt trước trái / phải | 2 | 168 × 133 × 20 | mộng đuôi én; úp mặt viết xuống bàn in (mặt nhẵn) |
| Mảnh mặt sau trái / phải | 2 | 168 × 125 × 20 | |
| Gờ chặn giấy + máng bút trái / phải | 2 | 160 × 24 × 20 | gờ cao 4 bo tròn; máng bút thấp hơn mặt viết 2 mm; in không support |
| Ray đế trái / phải | 2 | 207 × 14 × 26 | tai bản lề trước + 3 hốc chân chống |
| Chân chống | 2 | 70 × 12 × 8 | in 2 lần cùng một file |
| Thanh giằng sau | 1 | 194 × 11 × 6 | có hốc đai ốc M4 |

Vật tư: 4 bu-long M5 × 25 + đai ốc khóa (2 bản lề trước + 2 chân chống), 10 bu-long M4 × 16/25 + đai ốc (8 ghép mảnh, 2 thanh giằng), 4 vít M3 × 10 + đai ốc (gờ). 4 miếng cao su dán đáy ray.
Nhựa: thể tích đặc ~570 cm³ → ~450–550 g PETG.

## Thông số chính

| | |
|---|---|
| Mặt viết | 320 × 250, tấm dày 3 + lưới gân sâu 20; dầm chịu lực dày 5 tại x = ±80 |
| Góc | 10° / 15° / 20°; nhấc mặt, đặt đầu chân chống vào hốc khác trên ray |
| Điểm đỡ | 2 ray tại x = ±90 → nhịp giữa 160, mép ngoài chìa 80 mỗi bên (v0.1: nhịp 329 không đỡ giữa) |
| Ghép mảnh | 2 mộng đuôi én mỗi đường ghép (khe hở 0.2) + bu-long M4 qua gân |

## Tính toán (tải 150 N — tì cả hai tay + ấn bút, đặt ở chỗ xấu nhất)

| | |
|---|---|
| Ứng suất lớn nhất (tì mép ngoài, chìa 80) | **6.1 MPa** (< 10 MPa) |
| Võng giữa / mép ngoài | 0.2 mm / 0.4 mm (v0.1: 1.2 mm với 100 N) |
| Bu-long M4 đường ghép giữa | ~130 N kéo mỗi con |
| Chân chống (mỗi chân) | 59–87 N nén (< 1 MPa); đẩy ngang vào hốc tối đa 71 N ở 10° |

## Giới hạn đã biết

- Tì mạnh lên **máng bút** (phía trước bản lề) có thể làm kê chúi về trước; tì tay lên mặt viết thì không sao.
- Số liệu bền là tính tay, chưa in thử.

## Việc tiếp theo

- [ ] In thử 1 mảnh mặt trước + 1 ray + 1 chân chống: thử khớp đuôi én, bản lề, hốc chân chống
- [ ] Đo chiều cao bàn/ghế thực tế nếu cần góc khác
