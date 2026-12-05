# Móc treo áo chữ J (moc-treo-ao)

Móc treo áo khoác / túi xách ~3 kg, dán VHB + 2 lỗ vít chìm dự phòng. Thiết kế theo tính toán lực để tránh gãy.

- **Phiên bản hiện hành:** _(chưa phát hành — bản nháp trong `work/`)_
- **Trạng thái:** chờ duyệt / in thử
- **Mã nguồn:** [src/moc_treo.forma](src/moc_treo.forma) · biên dạng sinh bởi [src/gen_profile.py](src/gen_profile.py) (sửa tham số ở đó rồi dán lại vào `.forma`)
- **Lịch sử:** [CHANGELOG.md](CHANGELOG.md)

## Thông số chính

| | |
|---|---|
| Kích thước | đế 30 × 90 × 5; móc nhô 30.4; họng móc 20; miệng móc cao 38.5 |
| Cánh móc | dày 7.5 (gốc) → 5 (đầu), thuôn; bán kính uốn tâm 10 |
| Gốc móc | 2 bo cong lõm R4 |
| Vát | đều 0.8 × 45° hai mặt |
| In | **nằm nghiêng** (biên dạng xuống bàn) — ứng suất uốn nằm trong mặt lớp, không cần support; ~26 g PLA |

## Tính toán (tải 3 kg, hệ số an toàn 3)

| | |
|---|---|
| Moment tại gốc | ~1370 N·mm |
| Ứng suất uốn gốc σ = 6M/(b·t²) | ~4.9 MPa; × hệ số dầm cong ~1.36 → **~6.6 MPa** (PLA in XY: 40–50 MPa) |
| Ứng suất khi treo thường (không hệ số) | ~2.2 MPa < 10 MPa (ngưỡng chảy dão của PLA khi treo lâu) |
| Băng keo VHB, đế 2700 mm² | ~0.47 kg treo lâu dài (quy tắc 3M) → **3 kg phải bắt 2 vít M4 đầu chìm** |

## Việc tiếp theo

- [ ] In thử, treo thử → chốt v1.0.0
