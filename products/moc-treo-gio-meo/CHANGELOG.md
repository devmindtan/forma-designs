# CHANGELOG — moc-treo-gio-meo

Định dạng: mới nhất ở trên. Loại thay đổi: **Thêm / Đổi / Sửa / Bỏ**. Quy tắc số phiên bản: xem CLAUDE.md gốc.

## [Chưa phát hành]

_(trống)_

## [1.0.0] — 2026-12-09 — bản phát hành đầu tiên

Móc treo giỏ bắt vít hình đầu mèo: mặt 60 × 68 × 6, móc J dẹt 14 × 12 bo lõm gốc R7, vát đều 0.8, 3 lỗ vít chìm; in nằm nghiêng. σ lớn nhất 7.4 MPa ở 5 kg × SF3.

Quá trình phát triển trước phát hành:
- v0.3 (đang làm, `src/`): **Thêm** bo lõm gốc móc R7, bo trong R4, bo ngoài R8, vát đều 0.8 mọi cạnh;
  mặt mèo dựng từ một biên dạng (đầu + tai) để đường vát liền; biên dạng sinh bằng `src/gen_profile.py`; σ = 7.4 MPa ghi trong comment.
- v0.2: **Đổi** móc tròn Ø10 → biên dạng J dẹt 14 × 12 có gân gốc; mặt dày 5 → 6; in nằm nghiêng.
  **Thêm** ảnh render xám (`work/meo_xam_*.png`).


Phản hồi in thử: _(chưa có)_

## Các vòng lặp trước phát hành (lưu trong `archive/`)

| Bản | File | Nội dung | Vì sao bỏ |
|---|---|---|---|
| v0.2 | `v0.2_moc-j-det-gan-tam-giac.forma` | Móc J dẹt 14 × 12, gân tam giác gốc | Gốc góc nhọn, chưa vát đều, chưa tính σ |
| v0.1 | `v0.1_moc-tron-d10.forma` | Móc tròn Ø10 + bi đầu, in nằm ngửa | Lớp in cắt ngang móc, gốc vuông → ước tính gãy ~5 kg, an toàn ~2 kg |
