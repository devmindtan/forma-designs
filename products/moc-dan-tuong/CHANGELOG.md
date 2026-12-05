# CHANGELOG — moc-dan-tuong

Định dạng: mới nhất ở trên. Loại thay đổi: **Thêm / Đổi / Sửa / Bỏ**. Quy tắc số phiên bản: xem CLAUDE.md gốc.

## [Chưa phát hành]

_(trống)_

## [1.0.0] — 2026-12-05 — bản phát hành đầu tiên

Đế 40×40×3.5, vòng lỗ Ø5.5 giọt nước, chân chóp cụt loe 2 phương, vát đều 0.8×45°.

Quá trình phát triển trước phát hành:

**Sửa** (2026-12-05, v0.6 — vát đều)
- Mọi cạnh lộ ra vát 45° × 0.8 (riêng mép đáy đế 0.4 để chống phình lớp đầu). Trước đó vát lẫn lộn 0.6–2 mm, chỗ phẳng chỗ tròn.
- Vòng + thân vòng dựng từ một biên dạng 2D duy nhất → đường vát chạy liền một vòng, hết khấc ở chỗ nối vòng–chân.

**Đổi** (2026-12-05, v0.5 — bớt góc cạnh)
- Vát vành vòng 0.8 hai mặt, vát miệng lỗ 0.8 (dây không bị cứa), góc đứng chân vòng vát (bát giác), vát mép đáy đế 0.4.

**Đổi** (2026-12-05, v0.4)
- Hạ phần dốc chân vòng: dốc kết thúc ở z=5.5 (trước 7.5), tâm lỗ nâng lên 11.5 → đáy lỗ cách đỉnh dốc 3.25 mm, luồn dây dễ.

**Đổi** (2026-12-05, v0.3 — gia cố chống gãy)
- Chân vòng thành khối chóp cụt loe cả 2 phương (trước chỉ loe theo X, dày 6 theo Y → kéo xiên dễ bẻ gãy).
- Vòng rộng 8 (trước 6), vành 3.75 (trước 3.25): tiết diện 2 chân 60 mm² (trước 39).
- Đế dày 3.5 (trước 3): cứng hơn, phân bố lực đều lên băng keo.

**Thêm** (2026-12-05)
- Đế dán 40×40 + vòng lỗ Ø5.5 giọt nước, chân loe 45°, in mặt dán xuống bàn không support.

Phản hồi in thử: _(chưa có)_

## Các vòng lặp trước phát hành (lưu trong `archive/`)

| Bản | File | Nội dung | Vì sao bỏ |
|---|---|---|---|
| 0.5 | `v0.5_vat-khong-deu.forma` | Vát từng khối riêng, kích thước khác nhau | Vát không đều, có khấc chỗ nối |
| 0.4 | `v0.4_doc-thap.forma` | Dốc thấp, cạnh còn sắc | Cần bớt góc cạnh |
| 0.3 | `v0.3_chan-loe-cao.forma` | Dốc chân vòng lên tới sát đáy lỗ | Dốc sát lỗ quá, khó luồn dây |
| 0.2 | `v0.2_vong-mong-6mm.forma` | Vòng rộng 6, chân chỉ loe theo X | Người dùng muốn chắc hơn, tránh gãy |
| 0.1 | _(không lưu, sửa trong cùng phiên)_ | Định in nằm nghiêng để lực kéo nằm trong mặt lớp | Xoay ra vòng bị treo giữa không trung; tính lại thì keo (~3 N) yếu hơn lớp in (~600 N) rất nhiều → in phẳng |
