# CHANGELOG — moc-treo-ao

Định dạng: mới nhất ở trên. Loại thay đổi: **Thêm / Đổi / Sửa / Bỏ**. Quy tắc số phiên bản: xem CLAUDE.md gốc.

## [Chưa phát hành]

**Thêm** (2026-12-05) — sẽ là v1.1.0
- **Móc tròn nhỏ** `src/moc_tron.forma` (thay hướng biến thể hẹp theo ý người dùng): đế tròn Ø44, chốt côn nghiêng 45° dài 36, núm cầu Ø13. ~2.7–4.4 MPa ở 1 kg × SF3; keo ~0.27 kg lâu dài.
- (Hướng cũ, bỏ) biến thể hẹp:
- Biến thể hẹp `src/moc_treo_hep.forma` (bề ngang 15), **thiết kế lại để bù lực**: cánh dày 12→8.5 (gốc 9→6), uốn R12.5, họng 16.8 (tay đòn ngắn hơn), đế dày 6, bo gốc R8.5/R6. Ứng suất ~4.7 MPa (3 kg × SF3) — ngang bản rộng 30. Keo 1020 mm² → ~0.18 kg lâu dài.
- Nháp 1 (chỉ thu hẹp, 9.4 MPa) lưu `archive/v1.1-nhap1_hep-cung-bien-dang.forma`.

## [1.0.0] — 2026-12-05 — bản phát hành đầu tiên

Móc chữ J dán VHB, đế 30×68, cánh thuôn 9→6 uốn R11, gờ đỡ R12, vát 0.8; in nằm nghiêng.

Quá trình phát triển trước phát hành:

**Bỏ** (2026-12-05, v0.4)
- 2 lỗ vít — chỉ dán VHB. Giới hạn tải treo lâu dài ~0.36 kg theo quy tắc 3M (phần nhựa vẫn chịu 3 kg × SF3).

**Đổi** (2026-12-05, v0.3)
- Đế ngắn lại 100 → 68 (vừa trên miệng móc). 2 lỗ vít chuyển thành nằm ngang cạnh nhau ở y=60 để tua vít không vướng móc.

**Đổi** (2026-12-05, v0.2 — gia cố)
- Gờ đỡ bo lõm R12 dưới cánh móc (trước R4): tiết diện gốc ~26 mm (trước ~16), ứng suất gốc giảm mạnh.
- Cánh dày 9→6 (trước 7.5→5), uốn R11; ứng suất lớn nhất ~4.7 MPa (trước 6.6) ở tải 3 kg × SF3.
- Đế cao 100, lỗ vít ở y=65 và 90.

**Thêm** (2026-12-05)
- Móc chữ J đế 30×90, cánh thuôn 7.5→5, uốn R10, bo gốc R4, vát đều 0.8; 2 lỗ vít chìm M4; in nằm nghiêng.

Phản hồi in thử: _(chưa có)_

## Các vòng lặp trước phát hành (lưu trong `archive/`)

| Bản | File | Nội dung | Vì sao bỏ |
|---|---|---|---|
| 0.3 | `v0.3_2-lo-vit.forma` | Đế 68, 2 lỗ vít ngang | Người dùng không cần lỗ vít |
| 0.2 | `v0.2_de-cao-100.forma` | Gia cố R12, đế cao 100 | Đế dài không cần thiết |
| 0.1 | `v0.1_canh-7.5-bo-R4.forma` | Cánh 7.5→5, bo gốc R4 | Người dùng muốn gia cố thêm, sợ gãy |
