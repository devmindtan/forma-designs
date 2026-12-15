# Changelog — mic-cai-ao

## Nháp — 2026-12-15 (tiếp): thân trụ tròn, giữ linh kiện, thân 2 nửa, khóa đầu mic
- Thân **trụ tròn Ø36** + đầu mic **Ø38** (người dùng: đầu tròn trên thân dẹt trông lệch).
- **Giữ linh kiện**: ray 2 bên cho ESP32 (rãnh 2.1, trượt từ trên); rãnh đáy cho mạch sạc; kệ + 2 gân giữ pin, nắp ép đỉnh; thanh ngang đỡ lưng nút; 2 vấu giữ INMP441 trên nắp.
- **Thân mở làm 2** (`than_truoc`, `than_sau`, cắt mặt y = 0): 2 vít M2×20 từ lưng (trụ Ø5 z56), gờ nắp nằm trong rãnh miệng thân nên nắp bị kẹp; **vòng đáy** `vong_day` ôm 2 nửa ở đáy (ép nhẹ, có thể nhỏ keo).
- **Đầu mic khóa vào nắp**: 4 ngón lẫy trên nắp, vấu 0.15 ăn vào rãnh trong đầu mic (ε 1.1 %, ngón in dọc Z ≤ giới hạn giảm 50 %).
- **Pin chốt LiPo 602030** (30 × 20 × 6, người dùng chốt). ESP32 chọn: ESP32-WROOM-32 D1 Mini Type-C (kích thước chưa đo, giả định 39 × 31).
- Kiểm: các cặp giao = 0; mọi chi tiết kín, 1 khối; không lòi ra ngoài thân (sai số đa giác < 0.1).
- **Vòng đáy không tuột** (người dùng hỏi): 6 ngón lẫy, vấu trong 0.25 ăn vào rãnh quanh đáy thân (z 4.6–5.4); gờ đáy 1.2 đỡ dưới thân. ε 1.4 % (ngón in dọc Z). Kéo xuống phải bẻ ngón ra bằng móng tay.

## Nháp — 2026-12-15 (nhánh mic-cai-ao/nhap): dáng mic mini
- Người dùng: hộp vuông có lưới vẫn "không giống mic", muốn **gọn lại giống mic**, **giữ pin LiPo**.
- Đổi dáng: thân dẹt đứng 37 × 18 × 64 (R8) + **đầu mic tròn Ø24** (trụ 8 + vòm) màu đen ánh kim, 4 vòng lỗ Ø1.4, đai nổi ở chân → cao tổng ~86.
- Bên trong 2 lớp: trước ESP32 D1 Mini đứng; sau TP4056 (USB-C ra đáy) + LiPo 502030. INMP441 trên nắp, thu âm lên đầu mic. Nút ở mặt trước. Kẹp áo sau lưng (ε 0.62 %).
- Chi tiết mới `dau_mic` (in úp miệng xuống). Bản cũ lưu `archive/v0.3_hop-bo-tron-luoi.forma`. Mã sinh: `src/gen_mic.py`.
- Kiểm: mọi cặp giao = 0; tất cả chi tiết kín, 1 khối.
- Sửa (người dùng: "phần đầu trông rời rạc"): đầu mic to lên **Ø31** (gần bằng bề ngang thân 37), trụ 7 + vòm, đai Ø32 ôm chân; 5 vòng lỗ; nắp đổi cùng màu đen với thân, bo mép R1.6 → thân + đầu thành một khối liền. Cao tổng 88.5. Kiểm lại: giao = 0, kín.

## Nháp — 2026-12-15 (nhánh mic-cai-ao/nhap): trông giống mic hơn
- Mặt trước có **lưới mic tròn Ø29**: lõm 0.6, viền nổi 0.9, 102 lỗ Ø1.2 xếp tổ ong bước 2.3.
- Lỗ âm INMP441 (Ø2 + ống dẫn âm) dời về **tâm lưới** (9, 0); module mic dời theo. Kiểm: mọi cặp giao = 0, nắp 1 khối kín, viền nằm trong đường bao.

## [Chưa phát hành]

### Nháp — 2026-12-14: bỏ thẻ nhớ, ghi âm truyền Wi-Fi
- Bỏ microSD + khe thẻ ở thành trái; ghi âm stream Wi-Fi sang điện thoại/máy tính.

### Nháp — 2026-12-14: bo tròn
- Góc R12, mặt trước vòm R2.6, lưng bo R3 (54 × 46 × 21); sắp lại linh kiện cho vừa góc bo (sạc USB-C giữa thành trái, pin dọc bên phải). Kiểm: giao = 0, 4 chi tiết 1 khối.

### Nháp — 2026-12-14: chuyển sang KHÔNG DÂY
- Hộp 50 × 42 × 20: ESP32 + INMP441 + microSD + LiPo + TP4056; nắp có ống dẫn âm; kẹp áo sau lưng ε 1.07 %.
- Kiểm: mọi cặp chi tiết/linh kiện giao = 0; 4 chi tiết kín, 1 khối. Bản có dây lưu `archive/`.

### Nháp — 2026-12-14 (nhánh `mic-cai-ao/nhap`)
- Bản đầu: thân Ø14 × 26, capsule Ø9.7 lõm 0.3, lưới cách capsule 1.0, kẹp áo ε 0.8 %, vòng C mở 7.5 bóp vào thân Ø10.
- Kiểm: các chi tiết không chạm nhau; thân/lưới/kẹp kín, 1 khối. Capsule và dây **GIẢ ĐỊNH**.
