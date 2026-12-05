# Móc treo áo chữ J (moc-treo-ao)

Móc treo áo khoác / túi xách ~3 kg, dán VHB + 2 lỗ vít chìm dự phòng. Thiết kế theo tính toán lực để tránh gãy.

- **Phiên bản hiện hành:** _(chưa phát hành — bản nháp trong `work/`)_
- **Trạng thái:** chờ duyệt / in thử
- **Mã nguồn:** [src/moc_treo.forma](src/moc_treo.forma) · biên dạng sinh bởi [src/gen_profile.py](src/gen_profile.py) (sửa tham số ở đó rồi dán lại vào `.forma`)
- **Lịch sử:** [CHANGELOG.md](CHANGELOG.md)

## Thông số chính

| | |
|---|---|
| Kích thước | đế 30 × 68 × 5; móc nhô 31.4; họng móc 20; miệng móc cao 52 |
| Cánh móc | dày 9 (gốc) → 6 (đầu), thuôn; bán kính uốn tâm 11 |
| Gốc móc | gờ đỡ bo lõm **R12** bên dưới + bo R5 bên trên → tiết diện gốc ~26 mm |
| Lỗ vít | 2 lỗ M4 đầu chìm nằm ngang cạnh nhau ở trên miệng móc (tua vít đi thẳng vào) |
| Vát | đều 0.8 × 45° hai mặt |
| In | **nằm nghiêng** (biên dạng xuống bàn) — ứng suất uốn nằm trong mặt lớp, không cần support; ~26 g PLA (khuyên PETG) |

## Tính toán (tải 3 kg, hệ số an toàn 3)

| | |
|---|---|
| Moment tại gốc | ~1350 N·mm |
| Ứng suất tại mặt đế (tiết diện 26 mm) | ~0.4 MPa |
| Ứng suất đoạn uốn σ = 6M/(b·t²) × hệ số dầm cong 1.42 | **~4.7 MPa** (PLA in XY: 40–50 MPa → dư ~9 lần) |
| Ứng suất khi treo thường (không hệ số) | ~1.6 MPa < 10 MPa (ngưỡng chảy dão của PLA khi treo lâu) |
| Băng keo VHB, đế 2040 mm² | ~0.36 kg treo lâu dài (quy tắc 3M) → **3 kg phải bắt 2 vít M4 đầu chìm** |

## Việc tiếp theo

- [ ] In thử, treo thử → chốt v1.0.0
