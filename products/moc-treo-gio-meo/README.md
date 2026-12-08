# Móc treo giỏ hình mèo (moc-treo-gio-meo)

Móc treo giỏ bắt vít tường, mặt hình đầu mèo (mắt, mũi, má, lòng tai nổi), móc chữ J dẹt có gân gốc.

- **Phiên bản hiện hành:** [v1.0.0](releases/v1.0.0/) (2026-12-09)
- **Trạng thái:** đã phát hành, chờ in thử
- **Mã nguồn đang làm:** [src/moc_treo_gio_meo.forma](src/moc_treo_gio_meo.forma) · sinh bởi [src/gen_profile.py](src/gen_profile.py) (sửa tham số ở đó, chạy `python3 -I src/gen_profile.py`)
- **Lịch sử:** [CHANGELOG.md](CHANGELOG.md)

## Thông số chính

| | |
|---|---|
| Kích thước | mặt mèo 60 × 68, dày 6; móc nhô 43, họng 10 × cao chặn 18 |
| Móc | biên dạng J dẹt rộng 14, dày 12; bo lõm gốc R7, bo trong R4, bo ngoài R8 |
| Vát | đều 0.8 × 45° mọi cạnh lộ của mặt mèo và móc |
| Gắn | 3 vít Ø4.4, hốc chìm Ø9 sâu ~1 (trán + 2 lỗ dưới má) |
| In | nằm nghiêng (lớp chạy dọc móc), PETG, 4–5 wall, gyroid 40–50 %, tree support + brim |
| Tải đề xuất | 5 kg; khâu yếu là vít/tắc kê |

## Tính toán (5 kg × SF3 = 147 N, quai đặt ở y = −30)

| | |
|---|---|
| Mặt mèo (tiết diện 14 × 19 gồm bo lõm) | M ≈ 3530 N·mm → σ ≈ 4.2 MPa |
| Hết bo lõm (tiết diện 14 × 12) | M ≈ 2500 N·mm → **σ ≈ 7.4 MPa** (treo thường 2.5) |
| Giới hạn | ≤ 15 MPa có SF, ≤ 10 MPa treo lâu → đạt |

## Việc tiếp theo

- [ ] Khách xác nhận: chỗ treo, khối lượng giỏ, cỡ quai, con vật/màu
- [x] Bo lõm gốc móc R7 ≥ 0.5·t, vát đều 0.8, tính σ ghi vào comment (v0.3)
- [x] Phát hành v1.0.0
- [ ] In thử + treo thử → ghi phản hồi vào CHANGELOG
