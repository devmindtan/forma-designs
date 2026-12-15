# CHANGELOG — da-penalty

## Nháp — 2026-12-15 (nhánh da-penalty/thiet-ke)
- Thiết kế đầu: sân 185 × 120, mâm sút xoay 3 nấc ±13° quanh vít M3, cần sút lò xo, nắp che giấu hướng; đế khung thành (miệng 90 × 34) + hộp điện, thủ môn treo trên servo SG90 nghiêng ±38°, joystick KY-023, Nano.
- Sân nối đế khung thành bằng 2 đuôi én thả từ trên xuống.
- Sửa theo góp ý: **servo nằm dưới**, thủ môn xoay quanh trục ở chân (z 3.7) đổ người ±70°; bỏ giá servo trên mái. Khung thành cao 40.
- **Sân chia 2 tấm** (95 + 90 × 120), dày 2.4 (trước 4), thanh chắn 1.6 × 10 — in nhanh, vừa bàn 220.
- **Nano không còn lơ lửng:** bỏ 2 ray dọc (đâm vào hàng header), thay bằng 2 bệ đỡ ở 2 đầu ngắn của mạch (chỗ không có chân), mặt dưới PCB cao 17 → đủ chỗ cắm dây Dupont cái vào chân. Đầu xa có vách chặn + 2 gót đè; đầu USB có 2 vách kê, lỗ USB trên vách hộp nâng lên theo.
- **Lỗ joystick nhỏ lại:** Ø20.6 → Ø18 (khe 0.4 quanh vòm ở mặt dưới nắp), vát miệng trên → không còn nhìn thấy bên trong hộp.
- **Mâm sút liền khối:** tấm đáy thành hình chữ nhật thẳng hàng với 2 vách bên (trước phình ra ở trục, lòi gờ), vát mép trên chung.
- **Thủ môn chuyển sang cơ hoàn toàn** (người dùng: phản ứng nhanh hơn): bỏ servo SG90, joystick, Nano, hộp điện và nắp hộp. Thủ môn dán vào **trục chữ D Ø6** chạy qua 2 gối trên đế, đầu sau gắn **cần gạt** (núm cầu Ø14, cao 46) bắt vít M3 — nghiêng cần là thủ môn đổ theo. Đế khung thành ngắn lại còn x 130..168.5. Kiểm: thủ môn ±70° cách gối/sàn ≥ 0.5, trục cách gối 0.2, cần cách gối 0.5.
- **Khung thành có lưới + mái hở:** lưới sau (x 154..155.2, 102 × 40) và 2 lưới bên (x 136..154.6) ô vuông 5 × 5, nan 1.5, liền đế; chừa ô trống quanh trục. Mái chỉ còn xà ngang + 2 thanh bên, khoét giữa → nhìn thấy thủ môn từ trên. Cần gạt thấp lại: núm tâm z 26 (trước 46), thấp hơn đầu thủ môn.
- **Bóng in** thay bi ve (người dùng: bi nặng, sút mạnh quá): 2 nửa cầu rỗng Ø16 dán lại, gờ định vị khe 0.15, ~1.4 g.
- **Sân rộng 200** (trước 120), dài 205, **chia 4 tấm** (100/105 × 140/60, dày 2.4) ghép đuôi én 2 chiều. Khung thành **150 × 72**, thủ môn to theo (tầm với ~66 từ trục chân).
- **Sút 6+ góc:** mâm 2 tầng — mâm xoay **tự do** (bỏ 3 nấc) + máng nghiêng quanh trục ngang: con trượt đẩy vào = chúi 6° (sệt), kéo ra = ngóc 11° (bổng, tựa 2 ray). ~~gờ 2.6 ở mũi máng~~ → **lỗ Ø4.4 dưới chỗ đặt bóng** (người dùng: gờ làm lệch góc bay): bóng lún 0.3, mép lỗ giữ tới dốc 16° > chúi 6°; khi sút bóng chỉ nhấc 0.3. Kiểm: xoay ±25° cả 2 độ cao không chạm nắp che/sân.
- **Khớp cầu** (người dùng: "joint tròn xoay thoải mái"): bỏ mâm xoay + trục nghiêng + con trượt. Máng tựa trên bi Ø16 (`chot_cau`, vít M3 từ trong máng) cắm trong cốc 6 ngón (`de_khop`, ép 0.1 → ma sát giữ góc, ε vào bi 1%). Ngắm mọi hướng trái/phải/lên/xuống liên tục. Kiểm: xoay ±22°, ngóc 17°, ngóc + xoay, chúi 6° → chỉ ép bi–cốc có chủ đích.
- **2 ngón kẹp bóng** ở mũi máng (thay lỗ Ø4.4): dầm 0.6 × 8 dài 10, vấu trong ngang xích đạo bóng, ép 0.3 mỗi bên, đối xứng → giữ bóng khi chúi, không lệch hướng bay (ε khi bóng đi qua 0.3%).
- Linh kiện mua: kích thước GIẢ ĐỊNH theo số liệu phổ biến, chờ người dùng đo.
