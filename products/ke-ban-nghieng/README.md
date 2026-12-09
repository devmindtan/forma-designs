# Kê bàn viết nghiêng (ke-ban-nghieng)

Kê bàn đặt lên bàn thấp, mặt viết A4 nghiêng 10° / 15° / 20° để đỡ cúi cổ. Mặt viết **phẳng hoàn toàn** (chỉ có gờ chặn giấy 4 mm bo tròn ở mép dưới), mọi chân đỡ nằm bên dưới. Mặt chia 4 mảnh để in trên Ender-3 V3 SE (220 × 220), ráp bằng mộng đuôi én + bu-long.

- **Phiên bản hiện hành:** [v1.0.0](releases/v1.0.0/) (2026-12-09)
- **Trạng thái:** đã phát hành, chờ in thử
- **Mã nguồn đang làm:** [src/ke_ban_nghieng.forma](src/ke_ban_nghieng.forma) · sinh bởi [src/gen_ke_ban.py](src/gen_ke_ban.py) (`python3 -I src/gen_ke_ban.py [góc]`, ghi luôn `work/in/*.forma` từng chi tiết ở tư thế in)
- **Lịch sử:** [CHANGELOG.md](CHANGELOG.md)

## Chi tiết (14 cái in)

Số thứ tự khớp ảnh tách rời `work/tach_roi.png`. File in: `work/in/stl/` và `work/in/3mf/` (nguồn từng chi tiết: `work/in/forma/`).

| Số | Chi tiết (file) | SL in | Kích thước in | Ghi chú |
|---|---|---|---|---|
| 1 / 2 | Mảnh mặt trước trái / phải (`manh_truoc_trai`, `manh_truoc_phai`) | 1 + 1 | 168 × 133 × 20 | mộng đuôi én; úp mặt viết xuống bàn in |
| 3 / 4 | Mảnh mặt sau trái / phải (`manh_sau_trai`, `manh_sau_phai`) | 1 + 1 | 168 × 125 × 20 | |
| 5 / 6 | Gờ chặn giấy + máng bút trái / phải (`go_trai`, `go_phai`) | 1 + 1 | 160 × 24 × 20 | gờ cao 4 bo tròn; in không support |
| 7 / 8 | Thanh giằng sau (`giang`) — hai thanh giống hệt | **2** | 160 × 11 × 6 | có hốc đai ốc M4; gặp nhau đúng giữa ray giữa |
| 9 / 10 / 11 | Ray đế trái / giữa / phải (`ray_trai`, `ray_giua`, `ray_phai`) | 1 + 1 + 1 | 207 × 14 × 26 | ray trái/phải ngang bằng mép mặt; ray giữa **đối xứng tại x = 0** |
| 12–14 | Chân chống (`chan_chong`) | **3** | 70 × 12 × 8 | in 3 lần cùng một file |

Xuất lại file in (sau khi chạy `gen_ke_ban.py`):
`cd work/in && for f in forma/*.forma; do n=$(basename $f .forma); npx -y forma-3d eval --strict --out stl/$n.stl $f; npx -y forma-3d eval --strict --out 3mf/$n.3mf $f; done`

Vật tư: 6 bu-long M5 (4 × M5×20 đầu dù cho hai mép, 2 × M5×30 cho ray giữa qua 2 vấu kẹp hai bên) + đai ốc khóa; 12 bu-long M4 × 16/25 + đai ốc (8 ghép mảnh, 4 thanh giằng); 4 vít M3 × 10 + đai ốc (gờ). 6 miếng cao su dán đáy ray.
Nhựa: thể tích đặc ~600 cm³ → ~480–580 g PETG.

## Thông số chính

| | |
|---|---|
| Mặt viết | 320 × 250, tấm dày 3 + lưới gân sâu 20; gân hông dày 5 làm dầm chịu lực |
| Góc | 10° / 15° / 20°; nhấc mặt, đặt đầu chân chống vào hốc khác trên ray |
| Điểm đỡ | **3 ray đối xứng**: hai ray ngang bằng mép trái/phải + một ray đúng giữa (tai kẹp giữa 2 vấu, chốt chịu cắt 2 mặt) → nhịp ~150, mép không chìa ra (v0.2: chìa 80, đè một bên bị hổng) |
| Ghép mảnh | 2 mộng đuôi én mỗi đường ghép (khe hở 0.2) + bu-long M4 qua gân |

## Tính toán (tải 150 N — tì cả hai tay + ấn bút, đặt ở chỗ xấu nhất)

| | |
|---|---|
| Ứng suất lớn nhất (giữa nhịp 150) | **2.9 MPa** (< 10 MPa) |
| Võng giữa nhịp / mép ngoài | 0.2 mm / ~0 mm (đè mép không còn bị hổng) |
| Bu-long M4 đường ghép giữa | ~130 N kéo mỗi con |
| Chân chống (mỗi chân) | 59–87 N nén (< 1 MPa); đẩy ngang vào hốc tối đa 71 N ở 10° |

## Giới hạn đã biết

- Tì mạnh lên **máng bút** (phía trước bản lề) có thể làm kê chúi về trước; tì tay lên mặt viết thì không sao.
- Bu-long chốt ở hai mép nhô ra ngoài mép mặt ~3 mm (đầu dù) — dùng đầu bằng nếu muốn phẳng.
- Số liệu bền là tính tay, chưa in thử.

## Việc tiếp theo

- [x] Phát hành v1.0.0
- [ ] In thử 1 mảnh mặt sau + 1 ray + 1 chân chống: thử khớp đuôi én, bản lề, hốc chân chống → ghi phản hồi vào CHANGELOG
- [ ] Đo chiều cao bàn/ghế thực tế nếu cần góc khác
