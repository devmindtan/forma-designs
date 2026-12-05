# Móc treo áo chữ J (moc-treo-ao)

Móc treo chữ J dán băng keo VHB (không khoan). Phần nhựa thiết kế theo tính toán lực, chịu 3 kg × hệ số an toàn 3; giới hạn thực tế là băng keo.

- **Phiên bản hiện hành:** [v1.0.0](releases/v1.0.0/) (2026-12-05)
- **Trạng thái:** đã phát hành
- **Mã nguồn:** [src/moc_treo.forma](src/moc_treo.forma) · biên dạng sinh bởi [src/gen_profile.py](src/gen_profile.py) (sửa tham số ở đó rồi dán lại vào `.forma`)
- **Lịch sử:** [CHANGELOG.md](CHANGELOG.md)

## Thông số chính

| | |
|---|---|
| Kích thước | đế 30 × 68 × 5; móc nhô 31.4; họng móc 20; miệng móc cao 52 |
| Cánh móc | dày 9 (gốc) → 6 (đầu), thuôn; bán kính uốn tâm 11 |
| Gốc móc | gờ đỡ bo lõm **R12** bên dưới + bo R5 bên trên → tiết diện gốc ~26 mm |
| Vát | đều 0.8 × 45° hai mặt |
| In | **nằm nghiêng** (biên dạng xuống bàn) — ứng suất uốn nằm trong mặt lớp, không cần support; ~26 g PLA (khuyên PETG) |

## Tính toán (tải 3 kg, hệ số an toàn 3)

| | |
|---|---|
| Moment tại gốc | ~1350 N·mm |
| Ứng suất tại mặt đế (tiết diện 26 mm) | ~0.4 MPa |
| Ứng suất đoạn uốn σ = 6M/(b·t²) × hệ số dầm cong 1.42 | **~4.7 MPa** (PLA in XY: 40–50 MPa → dư ~9 lần) |
| Ứng suất khi treo thường (không hệ số) | ~1.6 MPa < 10 MPa (ngưỡng chảy dão của PLA khi treo lâu) |
| Băng keo VHB, đế 2040 mm² | **~0.36 kg treo lâu dài** (quy tắc 3M, bảo thủ) — đây là giới hạn của móc |

## Việc tiếp theo

- [x] Chốt v1.0.0
- [ ] Biến thể hẹp 15 mm (`src/moc_treo_hep.forma`, nháp) → chốt v1.1.0
