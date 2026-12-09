# CHANGELOG — ke-ban-nghieng

Định dạng: mới nhất ở trên. Loại thay đổi: **Thêm / Đổi / Sửa / Bỏ**. Quy tắc số phiên bản: xem CLAUDE.md gốc.

## [Chưa phát hành]

_(trống)_

## [1.0.0] — 2026-12-09 — bản phát hành đầu tiên

Kê bàn viết nghiêng A4 320 × 250, 3 nấc 10/15/20°, mặt 4 mảnh ghép đuôi én + M4, 3 ray đế đối xứng (2 ngang mép + 1 giữa có vấu kẹp), 3 chân chống, 2 thanh giằng giống hệt, gờ chặn giấy 4 mm + máng bút thấp. σ 2.9 MPa ở 150 N; quét xoay không kẹt 3°–30°.

Quá trình phát triển trước phát hành:
- v0.4 (= v1.0.0): **Đổi** ray giữa về đúng tâm x = 0 (người dùng: ray giữa lệch 11 mm, 2 thanh giằng dài khác nhau).
  Khoét gân ghép quanh chốt giữa, **thêm** 2 vấu dày 5 kẹp tai ray / chân chống giữa (chốt M5 chịu cắt 2 mặt).
  Thanh giằng thành 2 thanh giống hệt 160 mm (1 file, in 2 lần). Bu-long ghép gân mảnh sau dời s 155 → 180 tránh hốc vấu.
  **Sửa** hốc vấu chân chống giữa nới ra trước 6 mm: quét xoay (`src/kiem_tra_xoay.py`) cho dư ≥ 21° phía trước, ~12° phía sau so với 3 nấc.
- v0.3: **Đổi** chân đế ra ngang bằng mép mặt (người dùng: đè một bên bị hổng vì mặt chìa 80 ngoài ray).
  Ray trái/phải bắt vào gân hông (dày 3 → 5), **thêm** ray + chân chống giữa bắt qua 2 gân ghép x = 0; thanh giằng chia 2 thanh.
  Nhịp ~159, không còn công-xon: σ 6.1 → 3.0 MPa, võng mép 0.4 → ~0 mm.
- v0.2: **Đổi** toàn bộ chân đỡ xuống DƯỚI mặt viết (người dùng: giá hai bên + gờ 12 mm vướng khi viết vở; cần chắc khi tì).
  **Bỏ** 2 giá đỡ hông có cột nấc nhô cao. **Thêm** 2 ray đế + bản lề trước, 2 chân chống + 3 hốc trên ray, thanh giằng sau, dầm chịu lực 5 mm tại x = ±80.
  **Đổi** gờ chặn giấy 12 → 4 mm bo tròn, máng bút hạ thấp hơn mặt viết 2 mm. Nhịp đỡ 329 → 160 (+ chìa 80): σ 6.1 MPa ở 150 N, võng 0.2–0.4 mm.
- v0.1: **Thêm** mặt A4 320 × 250 chia 4 mảnh (mộng đuôi én + M4), 2 giá đỡ 3 nấc 10/15/20° chốt M5, gờ chặn giấy + máng bút 2 nửa bắt M3. Người dùng chọn: A4, chỉnh 3 nấc, đuôi én + vít, gờ + rãnh bút.

Phản hồi in thử: _(chưa có)_

## Các vòng lặp trước phát hành (lưu trong `archive/`)

| Bản | File | Nội dung | Vì sao bỏ |
|---|---|---|---|
| v0.3 | `v0.3_ray-giua-lech.forma` (+ `v0.3_gen_ke_ban.py`) | 3 ray, ray giữa bắt một bên gân ghép | Ray giữa lệch 11 mm, 2 thanh giằng khác nhau |
| v0.2 | `v0.2_chan-x80.forma` (+ `v0.2_gen_ke_ban.py`) | 2 ray + chân chống tại x = ±90 dưới mặt | Mặt chìa 80 ngoài ray, đè mép bị hổng |
| v0.1 | `v0.1_gia-hong-3-nac.forma` (+ `v0.1_gen_ke_ban.py`) | Giá hai bên hông có cột 3 rãnh nấc, gờ 12 mm + máng bút | Cột giá nhô cao hai bên + gờ cao vướng khi viết; nhịp 329 không đỡ giữa |
