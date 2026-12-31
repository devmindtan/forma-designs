# Nhật ký bài học

Mới nhất ở trên. Mỗi mục: ngày · sản phẩm/phiên bản · bài học · cách áp dụng.
Bài học nào thành quy tắc chung → thêm vào skill `mech-design-3dprint`.




## 2026-12-31 · thap-xoay (nháp) — hộp xòe bằng chốt + rãnh

- **`loft` của Forma chia lại điểm theo chiều dài viền** (kể cả khi các mặt cắt cùng số điểm) → dạng có góc lõm bị nhòe, lưới vẫn kín nên kiểm máy không báo. Dạng bậc/khắc góc: lấy GIAO của hai khối đùn thẳng (mặt cắt xz × mặt cắt yz).
- **Các chi tiết quay cùng một góc quanh các chốt khác nhau thì chỉ tịnh tiến so với nhau** → điều kiện không chạm viết được thành công thức, khỏi dò.
- **Rãnh khoét gần vách khác phải kiểm cả hai đầu hành trình**: rãnh ăn thủng vách mà lưới vẫn kín, va chạm vẫn 0; đo độ dày thành mới thấy. Kiểm thêm "xoay lố 2° thì phải chạm" để chắc có đầu chặn.
- **Trần chóp vát góc**: hai mặt bên nghiêng 45° thì mặt chéo ở góc thoải hơn 45°, phải tính riêng.

## 2026-12-28 · robot-nhen v1.6.0 — chỗ cho mạch

- **Mạch có chân cắm phải tính chiều cao KHI ĐÃ CẮM DÂY**: PCA9685 trần 12 mm, cắm đầu servo + uốn dây khoảng 21.5 mm trên mặt bo. Đưa hàng chân ra ngoài khối cao và mở khe cho đầu cắm chui lên thì không phải nâng vỏ.
- **Đầu SG90 không tròn**: cạnh vòm trục còn vòm nhỏ, tổng 14.5 tính từ đầu thân gần trục. Lỗ qua đầu servo phải hình lỗ khóa.
- **Khớp xoay có mặt in trên support**: khe 0.4/phía vẫn chật khi in thật → dùng khoảng 1.0.
- **Kiểm khe bằng cách đẩy lệch từng chi tiết 0.29 ra 4 phía rồi đo giao**, giao = 0 ở vị trí đúng chưa nói được khe đủ.
- Script kiểm không ghi `.forma` tạm trong `products/`: viewer tự xuất từng file, nghẽn hàng đợi.

## 2026-12-25 · robot-nhen v1.5.0 — tách chi tiết cho dễ in

- **Chi tiết chữ U in một khối là phải kê support cao**: cắt ngang mặt phẳng lớn có sẵn (mặt miệng hốc) để phần còn lại nằm phẳng trên bàn; khấc đặt ở miếng nằm, hốc đặt ở mặt chạm bàn (miệng loe 0.4 chống phình lớp đầu).

## 2026-12-24 · robot-nhen — in thử v1.4.1: servo nhô 2 mm

- **Suy tỉ lệ ảnh từ một cạnh ĐÃ BIẾT CHẮC rồi đo mọi cạnh còn lại**, đừng lấy chính số nghi ngờ làm thước. Dùng thân 22.7 làm tỉ lệ nên không thấy thân thật cao 24.
- **Bản vẽ SG90 mỗi nơi một số** (đáy → tai 16 theo shop, hàng thật khoảng 17.2). Hốc servo: tựa bằng TAI, đáy hốc chừa ≥ 1.2, không để đáy servo chạm.

## 2026-12-24 · robot-nhen — rà vít và linh kiện

- **Số đo người dùng đưa phải ghi rõ là đường kính hay chiều cao**, rồi đối chiếu với tổng chiều cao của trang bán. Nhầm Ø7.5 thành cao 7.5 làm sai cả 3 khớp servo qua 2 bản phát hành.
- **"Không va chạm" chỉ đúng khi mô hình linh kiện đúng**: càng vẽ sai thì hốc vẽ theo càng vẫn "sạch".
- **Dời linh kiện trong thân phải kiểm giao với MỌI thứ trong thân, kể cả servo** (công tắc đâm servo xoay lọt qua v1.4.0).
- **Quét độ dày thành trên file in trước khi báo xong** (bắn tia từ mặt vào trong, báo chỗ < 0.8): kín + 1 khối không phát hiện được vách 0.1 mm sót giữa hốc và mặt cong.
- **Mỗi vít kiểm 3 thứ**: chi tiết bị kẹp/xoay trống > Ø vít + 0.6, chi tiết ăn ren có ≥ 1.5 × Ø vít nhựa, dưới đầu vít còn ≥ 1.2 mm.

## 2026-12-23 · robot-nhen v1.4.0

- **Kiểm "bắt vít được" bằng thể tích nhựa quanh lỗ vít**, không nhìn mặt cắt: rãnh dây/giếng dây khoét sau có thể ăn hết trụ vít mà lưới vẫn kín, va chạm vẫn = 0. Đo ống R0.85–2.4 quanh trục vít giao với chi tiết, cần ≥ 90%.
- **Giao của VÍT với chi tiết không mặc nhiên là "ăn ren"**: phải chỉ rõ chi tiết nào được ăn ren; vít giao với chi tiết xoay hoặc với servo là lỗi (v1.3.0 lọt cả hai ở khớp gối).
- **Xuất file CLI**: STL/3MF/STEP dùng `--unit mm` (không có thì 3MF/STEP ghi đơn vị mét); GLB lắp ráp cho viewer thì KHÔNG dùng `--unit`.
- **Cẳng/chi tiết hữu cơ**: vẽ hai mép viền ngang thành đường cong đã né sẵn đường quét khớp rồi loft; đừng dựng khối rồi cắt phẳng (nhìn "bị xén", "thô").

## 2026-12-23 · robot-nhen v1.3.0
- **Không in chi tiết nhỏ ăn khớp kim loại/nhựa đúc (then hoa trục servo)** trên máy FDM sai số lớn: in ra Ø4.9 < 5, không lắp được. Dùng càng servo có sẵn + hốc tay càng (+0.4) + vít.
- **Khe hở tối thiểu 0.3 mm/phía cho mọi lắp ghép** (người dùng). Rà toàn bộ khi chốt, kể cả chỗ "khít 0" như đệm chân.
- **Kiểm vị trí ra dây servo thật** (SG90: đầu gần trục) và đường nhét servo vào hộp — dây/đầu cắm phải có rãnh luồn suốt hành trình lắp.
- **Không để gì nhô dưới đáy** chi tiết gần đất (kẹp dây) — kiểm tư thế nằm nghỉ. Khuyên vòm in liền khó in → in rời, cắm hốc + keo.
- **Chi tiết đổi dày/mặt tiếp giáp thì dời theo mọi thứ gắn ở mặt đó** (gờ chống xoay, lỗ vít) — kiểm số khối từng chi tiết sau mỗi đổi.
- 1 vít thay 2 vít → luôn thêm chống xoay (gờ không tròn).

## 2026-12-23 · robot-nhen v1.2.0
- **Mọi chi tiết đặt trong vỏ phải có chỗ tựa thật**: sàn mạch v1.0–v1.1 nằm lơ lửng (R nhỏ hơn thành trong, không gờ đỡ), nắp vòm chỉ đặt chồng. Kiểm "cái gì giữ chi tiết này theo 6 hướng" cho từng chi tiết, không chỉ kiểm va chạm.
- **Cổng sạc/cổng cắm**: đầu cổng phải bằng mặt ngoài vỏ, lỗ = cổng + 0.3/phía; khoét mỏng thành trong (còn vỏ ≥ 0.8) thay vì khoét lỗ to. Phía sau mạch phải có gờ chặn lực cắm. Gộp đỡ + chặn thành 1 khối thay vì nhiều trụ lẻ.
- **Chi tiết lồi ngoài vỏ (công tắc, núm)**: kiểm khoảng cách tới rãnh/gờ trang trí trên vỏ, không chỉ va chạm khối.
- **Tách khớp thành 2 miếng**: kiểm lại từng miếng còn 1 khối — vòng R11 "thừa" lại là cầu nối moay-ơ với má; bỏ nó thì má rời làm 2.
- Ảnh bản chốt: dùng script ảnh chuẩn (`src/anh_phat_hanh.py`) để đủ ảnh lắp ráp, tách rời, bên trong, cận cơ cấu, hướng in.

## 2026-12-22 · robot-nhen v1.1.0
- **Càng chữ U ôm trục servo phải có một má rời.** Hai má liền khối thì lỗ then hoa không thể ấn vào trục theo phương trục (má kia chặn). Tách má mang moay-ơ, bắt bằng vít vào cầu nối; lợi thêm: mỗi miếng in nằm phẳng.
- **Chi tiết đối xứng gương: lật gương SAU khi xoay hướng in**, nếu không bản phải bị úp ngược mặt phẳng lớn (treo gấp đôi). Kiểm bằng so diện tích treo trái/phải phải bằng nhau.
- **`cyl` căn giữa theo z**: trụ dùng làm vùng cắt/giao phải `align_z0(0)` trước khi xoay; thay thế hàng loạt bằng regex dễ sót chỗ có ngoặc lồng → đếm số khối từng chi tiết sau khi tách.
- Ưu tiên vít người dùng có sẵn (M2.5), giữ M3 ở trục chịu lực.

## robot-nhen v1.0.1 (2026-12-22)
- Xuất GLB/STEP **lắp ráp** phải có `--scene`; không có thì chỉ ra chi tiết cuối. Kiểm số node GLB trước khi phát hành.
- Script tách dòng `ten = ...` phải gom cả dòng nối tiếp `  | ...`; kiểm file in bằng render, không chỉ đếm khối.
- Khớp xoay: mọi mặt tròn quanh một trục (hộp servo, má càng, vòng đỡ) phải **đồng tâm trục và cùng bán kính**; đầu tròn lệch tâm nhìn thành bậc khuyết (v1.0.2).
- Thanh/vòm nối vào cầu nối tròn: đầu thanh đặt TẠI tâm tròn và rộng < đường kính (≈ 0.93·D), nếu không 2 góc vuông lòi ra.

## robot-nhen v1.0.0 (2026-12-22)
- Tư thế đứng của robot chân phải đặt theo **vị trí bàn chân** (IK), không theo góc khớp: nâng gầm bằng góc làm chân khép vào thân.
- Gầm cao = chân gần duỗi thẳng = hết dự trữ bù nghiêng → tự hạ gầm theo góc nghiêng (dự trữ ≈ tan(nghiêng) × bán kính chân).
- Nhấc chân/bước dài trong chu kỳ ngắn làm servo bão hoà → rung, ngã: giới hạn nhấc ≤ 60·T mm, bước ≤ 120·T mm (SG90).
- Kiểm ổn định phải đo **độ rung** (RMS tốc độ góc thân), không chỉ góc nghiêng lớn nhất; quét nhiều tổ hợp thông số × địa hình trước khi báo xong.
- Robot có servo ở chân: thiết kế đường dây từ đầu — khe thoát dây ở hốc servo, khuyên giữ dây in liền (lỗ ≥ đầu cắm + 1 mm/phía), lỗ dây đáy thân cạnh khớp xoay.
- Máy in sai số lớn: hốc servo 0.4/phía, lỗ quay M3 Ø3.6, then hoa ăn trục servo +0.15 bán kính và in thử trước.

## khuon-banh-tho v1.0.0 (2026-12-21)
- Offset hình ghép (tròn + elip) bằng phóng bán kính từng hình: chỗ lõm giữa 2 hình (khe giữa tai) bị hở/đáy phẳng → phải lấp khe riêng bằng bán nguyệt đồng tâm với đầu thanh trong.
- Lưỡi vát dựng bằng bậc: bậc = chiều cao lớp in (0.2) để không thấy nấc; mép mỏng nhất ≥ đầu phun (0.4–0.5).

## xe-tang-tan-cong vi-sai-kep v1.0.2 (2026-12-20)
- Lỗ cho thép Ø3 vẽ Ø3.0 in ra quá chật (FDM lỗ nhỏ ~0.2–0.3): dùng **Ø3.3 lỗ giữ** (đẩy tay + keo), **Ø3.5 lỗ quay**.
- Bộ hành tinh in FDM: thu nhỏ bánh trời 4% + hành tinh 3%, răng trong vành phóng ~3% mới quay trơn.

## xe-tang-tan-cong vi-sai-kep v1.0.1 (2026-12-18)
- Bộ hành tinh: quỹ đạo bị vành trong cố định nên khe trời–hành KHÔNG tự có khi chỉ cộng khe cho các cặp ăn ngoài. Phải thu nhỏ bánh trời (~4%) hoặc bánh hành tinh; kiểm bằng xoay riêng bánh trời tìm góc lắc.

## xe-tang-tan-cong súng v2.0.0 (2026-12-17)
- Cơ cấu nạp lò xo: **không giữ tải qua chuỗi bánh răng**. Dùng lẫy hãm chặn thẳng chi tiết mang tải; bánh răng chỉ kéo rồi nhả.
- Trục bánh răng chịu tải phải **đỡ hai đầu**; xếp các bánh khác trục lệch theo y để không bánh nào quét qua đầu trục bánh kia.
- Tìm pha răng bằng quét góc (giao = 0), rồi kiểm "lệch thêm vài độ thì chạm" để chắc răng đang ăn chứ không bị cắt mất.
- Khoảng tâm +0.4–0.5 cho ra cửa sổ chỉ ±1°; người dùng thấy chặt → +0.2 nữa, và mặt bánh khác trục cách ≥ 0.8.
- In được: kiểm bằng quét mặt hướng xuống > 45° trên STL đã xoay; chi tiết dài nối với khối khác thì tách, đừng thêm chân đỡ tốn nhựa.

## xe-tang-tan-cong súng v1.1.3 (2026-12-16)
- Xuất bản phát hành bằng cách chép bản cũ rồi xuất đè chi tiết đổi: lệnh xuất lỗi (tên đã `del` trong nguồn) bị lọc mất → file cũ nằm lại. **Sau khi xuất, so md5 với bản trước — chi tiết đổi phải khác**; không lọc bỏ dòng ERR.

## xe-tang-tan-cong vi-sai-kep v1.0.0 (2026-12-16)
- Kiểm va chạm với **mặt bàn** ở **tư thế đặt thật**: tay quay xanh xuyên đáy 3 mm mà cảnh nằm nghiêng không lộ. Cảnh lắp ráp luôn xoay về tư thế dùng, thêm khối `dat` vào bộ kiểm.
- Chi tiết chữ L (đế + vách) khó in → tách tấm phẳng, bắt vít vào lỗ mồi Ø2.5.
- Gờ/mặt bích nhô ngang trên chi tiết in đứng (S1/S2) → thay bằng côn 45°; kiểm lại biên siết vì côn có thể chạm chi tiết bên cạnh (s1–s2 chạm 0.018 khi siết, thu côn r9.3 → 9).

## 2026-12-15 — xe-tang-tan-cong v1.1.2
- Piston PETG trong xi lanh in: khe 0.15/bên ở vành đầu và 0.4/bên ở váy là **quá chật** (cạ, không mượt). Dùng ≥ 0.5/bên cho vành có O-ring (O-ring lo kín), ≥ 0.6–0.7/bên cho váy dài; răng trong rãnh ≥ 0.6/bên.
- Ống/trụ dài nhô khỏi chi tiết lớn: **in rời + chốt dán** (in nằm ngang cho chắc) thay vì in đứng liền. Lỗ dẫn khí nhỏ Ø1.2 khó in sạch → thay bằng rãnh dọc hở trên mặt trụ.

## xe-tang-tan-cong v1.1.0 — 2026-12-15
- **Xi lanh có khe cho thanh răng:** khe phải luôn nằm SAU giooăng piston ở mọi vị trí hành trình, kể cả lùi hết — nếu không khí thoát qua khe (v1.0.x mất 16/20 mm nén). Kiểm bằng dò `box(1,1,1) ∩ xi_lanh` dọc trục phía trước giooăng.
- Khe phải hở ra tới đầu mà chi tiết luồn vào, nếu không thanh răng bị chặn.
- Rà lắp bằng **mô phỏng đường lắp**: dời chi tiết theo hướng lắp (thả theo z, trượt theo trục) nhiều bước, `intersect` = 0 từng bước. Chi tiết nhô ra (ống đẩy) hay vướng vách khi thả.
- Bánh răng ăn với thanh răng: lắp **bánh răng sau cùng, trượt theo trục** — răng tự lọt vào khe răng, không cần canh góc.
- Rãnh O-ring trong lỗ (rãnh kín) khó lắp với chi tiết in liền: làm **hốc mở ở mặt đầu** + chi tiết kế bên giữ lại.
- Chi tiết chịu kéo nối vào thành mỏng: kiểm chiều dài bám (v1.1.0 thanh răng bám 7.8 → 26 mm).
- Người dùng xin số phiên bản nhảy bậc (1.1.1) → vẫn theo quy ước một bậc (1.1.0) và nói rõ lý do.

## xe-tang-tan-cong v1.0.0 — 2026-12-15
- **Rà theo thứ tự lắp trước khi phát hành:** chi tiết liền khối nằm hai bên một vách (bánh răng trong hộp + tay quay ngoài hộp) → không lắp được; tách rời, nối bằng đầu lục giác + vít. Vỏ kín 2 mặt nhốt bánh răng → hở 1 mặt + tấm che rời.
- Lỗ tấm che phải đủ to để luồn chi tiết đã lắp trước (bánh răng khuyết Ø21 qua lỗ Ø22.6).
- Cơ cấu cóc: kiểm bằng `intersect` khi quay ngược vài độ (phải chạm = chặn) và nghiêng cóc (phải không chạm = nhả).
- Đuôi đạn có lỗ: lỗ phải **nhỏ hơn** mũi ống đẩy, nếu không ống đẩy chui vào kẹt đạn (người dùng phát hiện).
- "Xoay nạp bằng tay" = giữ hộp số, thay servo bằng tay quay; không tự đổi sang cơ cấu khác (kéo núm). Kéo thẳng không hộp số thì quá nặng (~2.5 kg).
- Một thư mục `src/` chỉ một file `.forma` có cảnh lắp, nếu không web mở nhầm file.

## xe-tang-tan-cong (nháp) — 2026-12-12
- **Kiểm tra hở bắt buộc trước khi gửi:** tô đỏ mọi chi tiết bên trong, render vỏ từ 6 hướng + lật úp (front/back/left/right/top/bottom/iso). Chỗ nào thấy đỏ là hở. Lint không bắt lỗi này. Người dùng bắt được 3 lần liên tiếp trước khi có bước này (script mẫu: `products/xe-tang-tan-cong/src/kiem_tra_ho.py`).
- Gọt thân theo biên dạng → rà lại MỌI hốc bên trong (hốc bánh răng, rãnh piston, xi lanh) xem còn ≥ 1.5 vách; nắp phải phủ hết rãnh mở phía trên.
- Vỏ hộp số gắn ngoài phải kín cả mặt áp vào thân — thân có thể không che hết.
- Bánh răng khuyết: mép cắt đặt ở **giữa khe răng** (răng ở k·360/z), không cắt ngang răng.
- Bánh răng ăn khớp: kiểm bằng `intersect` quét theo góc; dời thử thanh răng ±1.2 để chứng minh có ăn (vol > 0), không chỉ "empty".
- Cảnh lắp ráp cho web phải tên `work/lap*.forma` / `xe*.forma`, không thì web hiện file src (chi tiết ở tư thế gốc).

## 2026-12-14 · tổng hợp từ tay-cam-dieu-khien / yoyo / viewer

- **Linh kiện mua: lấy BẢN VẼ NHÀ SX trước khi vẽ, và hỏi đúng mã hàng.** Tay cầm vẽ theo Waveshare 2.8" nhưng người dùng
  dùng ILI9341 MSP2807 (86×50, không có MCU) → khung màn sai. Joystick PS2 đoán kích thước vòm. → Bắt đầu mỗi sản phẩm
  bằng bảng BOM có link + kích thước đã xác minh; chưa xác minh thì ghi "GIẢ ĐỊNH" trong README và hỏi lại.
- **Chi tiết ghép thêm (vòm, ụ) phải bắt đầu từ thân và cắt theo đường bao vỏ** (`intersect(extrude2d(đường bao))`),
  nếu không sẽ có gờ thừa/bậc ở chỗ nối — người dùng thấy ngay trong viewer.
- **Phụ kiện gắn rời phải lắp được mà không tháo chi tiết khác** (miếng chặn joystick: tách 2 mảnh, chốt định vị).
  Luôn tự hỏi "lắp vào bằng cách nào?" trước khi gửi.
- **Không để phụ kiện lòi ra ngoài đường bao sản phẩm**; kiểm `cut(_ngoai)` = 0.
- **Viewer phải thấy mọi nhánh chưa gộp** (đã làm: đọc thẳng từ git) — không gộp nhánh chỉ để xem.

## xe-tang-trinh-sat v2.1.0 — 2026-12-13
- **Khối thẳng đứng trong thân có thành loe/thóp** (trụ, gờ) sẽ lòi ra ngoài ở đoạn thóp → luôn `intersect` khối thêm với vỏ ngoài; kiểm bằng `chi_tiet | cut(vo_ngoai)` = 0.
- **Ray/chi tiết gắn thêm ở đầu thân bo góc** phải cắt theo đúng khung bo của thân (cùng kích thước + R), không dùng khung "na ná".
- **Trục bản lề đặt ngoài mặt thành** (tâm cách thành ≥ R đốt) — đặt trên thành thì rãnh chừa đốt khoét thủng thành.
- **Camera + đèn flash**: đặt ống kính sát vách, có ống che sáng giữa đèn và vách; khoảng trống trong khoang làm ánh đèn dội vào ống kính.
- Cần nhựa mảnh cao (L/t ≥ 3) chịu lò xo dễ gãy → thép Ø2 ép vào gốc ngắn + chụp in rời.
 — 2026-12-13
- **Bề dày mạch phải tính cả linh kiện**: ESP32-CAM dày 4.5 (không phải PCB 1.6) → khe giữ 4.8. Hỏi/đo trước khi vẽ rãnh.
- **Giữ mạch ở giữa mặt sau** (giữa 2 hàng chân), không kẹp 2 mép có chân; dupont cần ~22 mm + chỗ uốn ~8 phía sau.
- Thêm vách/khối **sau khi đã khoan lỗ** sẽ lấp lỗ → luôn khoan lại lỗ/hốc sau mọi `add` mới trên cùng chi tiết.
- Vít đi xuống qua nắp: kiểm tra **mũi vít với linh kiện bên dưới** (M3 × 25 đâm L298N) — mô hình vít thật vào cảnh rồi `intersect`.
- Khi cắt chi tiết thành 2 phần (thân/nắp), rà mọi trụ/khối vắt qua mặt cắt — phần trên thành "treo lơ lửng".
- Khớp bản lề in nằm: đặt trục sao cho **mặt khớp phẳng với mặt tấm** → in úp không support.
- Kiểm tra khe chi tiết quay bằng cách **dịch chi tiết 0.5/1/2 mm rồi intersect** — tìm nhanh khe thật.
- Biến thể "bỏ giảm xóc" sinh tự động từ nguồn có giảm xóc (xoá dòng tay đòn, thêm vấu + lỗ trục) → kiểm tra lại va chạm vấu mới (vấu trong bánh 1 chạm motor).

## xe-tang-robot v1.2.0 — 2026-12-12
- **Hỏi số đo thật trước khi chỉnh bước răng**: đoán bước 10.15 sai; người dùng kéo căng 10 mắt = 100 mm → bước 10.05. Hõm răng in nhỏ lại → chừa thêm ~0.1 bán kính.
- **Núm ép lên trục phải ôm ≥ 2 × Ø trục** (6 mm cho Ø3): ôm 3 mm thì tuột. Tính chiều dài trục theo độ sâu núm, không ngược lại.
- Lỗ D cho trục motor TT: in ra hụt ~0.25; 5.7 × 4.0 vừa.
- Bản lề phải bám vào **phần vách phẳng**, không đặt trên góc bo (gần như không dính).
- Chi tiết gắn chìm (công tắc): chỉ khoét lỗ cho núm + hốc định vị, không dựng hộp bao bên trong.
- Mái xiên phía trên → tách tấm rời in úp rồi dán, thay vì in support. Hỏi rõ phạm vi cắt.
- File in tách từ nguồn chung: luôn `del` chi tiết gốc khi đã có bản `_in` xoay, nếu không sẽ xuất 2 khối chồng nhau.
- CLI `render` cảnh nhiều chi tiết phải có `--scene`, thiếu thì chỉ vẽ chi tiết cuối.

## xe-tang-robot v1.1.0 — 2026-12-11
- **Mô phỏng phải có đủ phần cứng** (vít, tán, trục, khối giả motor có trục 2 bên): chỉ khi thêm vít/trục vào cảnh mới lộ lỗi lỗ bánh không xuyên hết moay-ơ, rãnh căng lệch tâm 1 mm, trục trong 2 motor đâm nhau.
- Lint **NEAR_GAP < 0.5** giữa chi tiết quay và thân = lỗi (FDM dính/cọ), không phải "ổn". Khe quay tối thiểu 0.3–0.5.
- Khoét hốc/làm dày thành → rà lại mọi lỗ gần đó (lỗ vít nắp, lỗ trục mù) — lint không bắt lỗ thủng ra mặt hốc trên cùng chi tiết.
- Motor TT thật: mặt hộp số 18.8, đầu phía lon to hơn 1 mm/mặt (sau khi cắt vấu), trục ra 8, 2 lỗ M3 cách 17.5 / cách trục 21. Hỏi ảnh + số đo trước khi dựng ngăn motor.
- Bánh dẫn cố định: tính vị trí theo bước hiệu dụng = bước + ~1/4 khe chốt (10.04 cho khe 0.2/khớp).
- Trục chung xuyên thân (thép Ø3, lỗ thân Ø3.2, lỗ bánh Ø3.5, núm ép Ø3.1) gọn và chắc hơn vít đơn từng bánh.

## banh-xich-robot v1.0.0 — 2026-12-10
- Vít giữ bánh vào trục motor: tính chiều dài vít từ mặt ngoài tới đầu trục + ~5 ăn ren. Lỗ trục sâu quá để trống → vít dài bất thường (M2 × 30). Khoét hốc đầu vít tới sát đầu trục, để đáy 1.5 → dùng được vít chuẩn M2 × 8.
- Nắp/chi tiết dán thêm lên mặt bên của xích phải nằm **chìm trong hốc** — khe mặt bích bánh chỉ 0.5/phía, thêm bề dày là kẹt.
- Ảnh mặt cắt lắp ráp: chi tiết nằm hẳn ở nửa bị cắt (cut ra rỗng) phải bỏ khỏi cảnh, nếu không Forma báo "empty result".

## 2026-12-10 · banh-xich-robot (nháp v0.1)

- **Xích kiểu chốt quấn bánh sao:** giữa 2 chốt, lưng mắt xích nằm ở bán kính R·cos(180°/N) + h (h = khoảng từ tâm chốt ra lưng) → răng sao phải thấp hơn đó. Tai đặt sát lưng (h = 0) thì răng chỉ ăn ~1.7 mm; đẩy tai vào trong 2 mm (chân tai đặc) → ăn ~3.3.
- Lắp vòng xích kiểm tra: đặt chốt theo **dây cung** đúng bước (góc 360/N trên cung bánh), đoạn thẳng là bội số bước; đặt theo chiều dài cung làm lệch dần.
- Forma `mirror(y)` **thêm** bản đối xứng (hợp với bản gốc), không chỉ lật → dùng `rot(0,0,180)` + `move`.
- Mặt bích trên của bánh in đứng: vát côn 45° thay vì đĩa phẳng nhô ra (khỏi support).

## 2026-12-10 · ke-camera-ban v1.0.0

- **Camera mua sẵn: tra ren gắn trước** (Rapoo không công bố; review ghi 1/4"-20) → ghi rõ trong README là chưa xác nhận, bảo người dùng thử ốc chân máy ảnh.
- Chỉnh cao: người dùng chọn **ống lồng + núm** thay cột ghép đoạn (phải tháo vít). Tiết diện vuông → không tự xoay, khỏi cần then.
- zsh không tách từ biến `$P` trong `for p in $P` → chạy vòng lặp xuất file bằng `bash -c`.
- Chi tiết xoay quanh trục: quét góc bằng `move(-trục) | rot | move(+trục)`; sai tâm cho kết quả va chạm ảo.

## 2026-12-09 · kep-ghe-gap doi-khop-gai (nháp v3)

- **Mỗi lần sửa hình học phải render lại ảnh**, không chỉ xuất lại STL/3MF: người dùng nhận ra ảnh cũ (lỗ trục chưa thu nhỏ). Xuất file in và render ảnh luôn đi cùng một bước.
## 2026-12-09 · ke-ban-nghieng (nháp v0.2)

- **Chi tiết xoay: kiểm tra cả hành trình, không chỉ các nấc dừng.** Quét góc tương đối (chân chống so với mặt) rộng hơn dải làm việc ±15–20° bằng script lint; bản đầu chỉ dư 6° ở nấc 20°. Lưu script quét trong `src/` để chạy lại mỗi lần sửa.

- **Người dùng muốn đối xứng**: chi tiết lệch tâm (ray giữa lệch 11 mm, 2 thanh giằng khác nhau) bị coi là lỗi. Điểm đỡ ở đường ghép giữa: khoét gân ghép + 2 vấu kẹp hai bên tai (chốt cắt 2 mặt) để tai nằm đúng tâm; chi tiết đối xứng → một file in nhiều lần.

- Ảnh tách rời: chỉ đẩy chi tiết lên theo Z thì tấm mặt che hết chân đế ở góc iso → dời nhóm chân đế ra hẳn phía trước (−y) và tô màu theo nhóm chi tiết.

- Script sinh mã **không được xoá cả thư mục xuất** (`work/in/`): chạy lại để xem số liệu đã xoá mất STL/3MF. Chỉ xoá đúng loại file nó tự sinh (`.forma`); luôn xuất file in là bước CUỐI và `ls` kiểm tra trước khi báo xong.

- **Đồ dùng để viết: không được có gì nhô lên mặt viết** ngoài gờ chặn thấp bo tròn (≤ 4 mm); giá/cột ở hai bên hông và gờ cao 12 mm bị người dùng chê vướng. Đặt chân đỡ, bản lề, chân chống hết dưới mặt.
- Tấm rộng: ~~đỡ ở x = ±W/4~~ → người dùng chê "đè một bên bị hổng" (chìa W/4 ngoài chân). Đồ tì tay: **chân đế phải ngang bằng mép mặt**; thiếu cứng thì thêm điểm đỡ giữa (3 ray), không dời chân vào trong.
- Hốc chân chống phải cắt **theo hướng chân chống** ở từng góc (không cắt thẳng đứng), nếu không thân chân chống đâm vào ray ở góc thoải.
- Tai bản lề cạnh mép trước: khi nghiêng nhiều, gân mép trước quét xuống sát tai → cho chân tai lùi ra sau, kiểm tra ở góc lớn nhất.

## 2026-12-09 · ke-ban-nghieng (nháp v0.1)

- Chi tiết lớn hơn bàn in: tấm 160 × 250 **không** xoay chéo được trên bàn 220 (cần w·cosθ + h·sinθ ≤ 220 cả hai chiều) → chia lưới 2 × 2.
- Cơ cấu nấc góc với chốt cố định quanh một trục **không** vào được rãnh ngang: chốt chỉ đi theo cung tròn. Cho chốt trước trượt trong rãnh dài (16) để mặt dịch ra trước rồi thả chốt sau vào rãnh nghiêng; kiểm tra đường đi bằng script (khe hở nhỏ nhất với mặt cột).
- Lỗ chốt xuyên gân hông phải tránh gân ngang bên trong (đầu bu-long M5 Ø8.5) → chọn khoảng cách chốt cho lệch gân.
- Gờ/máng in nằm: vách trong nghiêng 45° thay vì nhô ngang để không cần support.

## 2026-12-08 · moc-treo-gio-meo (nháp v0.3)

- **Bắt đầu phiên ở ~ thì CLAUDE.md của repo không tự nạp** → đã đặt nhầm sản phẩm ra ngoài `products/`. Luôn `cd` vào repo và đọc CLAUDE.md trước.
- Biên dạng sinh bằng Python: điểm đầu trùng điểm cuối hoặc 2 điểm sát nhau (< 0.3 mm) → `bevel` báo tự cắt hoặc tự thu vát về ~0; lọc điểm sát nhau trước khi dán.
- Bo lõm trong một góc lõm: tâm cung nằm **trong vùng trống** (vd góc trong (y_in, z) → tâm (y_in + R, z + R)); đặt tâm sai bên thì cung khoét vào vật liệu và vát bị thu nhỏ.
- Mặt phẳng lớn có nhiều đỉnh trên viền bị bóng loang tam giác khi render → `| flat()`.

## 2026-12-06 · gia-remote v1.0.0

- Forma: `bevel(top_rim)` trên vật rỗng (box cut box) hay báo tự cắt → vát khối đặc trước rồi mới khoét hốc; vát mép trong bằng `loft` (2 đa giác cùng số điểm).
- Hai khối ghép có mặt bên trùng nhau + vát riêng → lộ gờ/rãnh ở đường nối. Cho chúng cùng bề rộng (một mặt liền), góc nối làm vuông.
- Cung bo của tấm lưng phải bắt đầu **đúng** cao độ miệng túi, thấp hơn là lộ mép lưỡi liềm.
- Khoét xuyên hoa văn có đảo (tâm bông tuyết) → mảnh rời; dùng khắc chìm.
- Người dùng thích bề mặt "mượt": đầu vát cụt (tam giác nhỏ) chỗ gặp mặt khác bị coi là lỗi → bỏ vát chỗ đó.
- Forma CLI (`npx forma-3d`, file .forma) nhanh hơn MCP để lặp và xuất hàng loạt; comment dùng `#`, không dùng ký tự `—`.

## 2026-12-05 · kep-ghe-gap (nháp v2)

- **"Chọn" ≠ "chốt phát hành"**: chỉ phát hành khi người dùng nói rõ chốt/phát hành.

- **Đo thật trước khi thiết kế:** ống ghế giả định Ø22, thực tế Ø18 → làm lại cả ngàm (MAJOR). Hỏi số đo bằng thước kẹp ngay từ đầu.
- Ống nhỏ hơn → càng ngắn hơn → cứng hơn nhiều (P ~ 1/L³): giảm dày càng để giữ lực rút như cũ.
- Tay đòn mang ngàm treo lệch trục bản lề: lực kéo luôn tạo mô-men theo chiều gập → bản lề gập **bắt buộc có khóa**;
  bản lề trục vuông góc tường thì không cần khóa nhưng gập không gọn. Cân đối gọn/khóa sớm, đưa phương án cho người dùng.
- Tấm cantilever mỏng mang bản lề: tính ứng suất (4 mm × 38 mm ra ~85 MPa) → làm thân đặc, tai ngắn.

## 2026-12-05 · yoyo-looping (nháp)

- **Linh kiện mua sẵn: tra kích thước chuẩn, không dùng số "approximately" trong hướng dẫn.** PDF ghi vòng bi
  "13 × 6.1 × 3" — thật là 1/4 × 1/2 × 1/8 in (6.35 × 12.7 × 3.175); thiết kế theo số làm tròn → trụ lắc, kẹp lệch.
- Yoyo vòng bi: gờ đệm chỉ chạm vòng trong; khoảng giữa 2 gờ = đúng bề dày vòng bi; trụ định tâm khe ~0.025.
- Chi tiết tháo được: 2 nửa giống nhau + hốc lục giác cho đai ốc / đầu vít trụ (Ø7 vừa lục giác 7.2 AF).

## 2026-12-05 · kep-ghe-gap v1.0.0

- Ngàm chữ C ôm ống: tính **lực rút** P = b t² E ε/(6L), W ≈ 2P(μ+tanα)/(1−μ tanα), không chỉ ε. Bản đầu ε 2.1% nhưng
  lực rút ~170 N (quá cứng, dễ bong keo) → càng 2.5→2.2, miệng 17.5→19 → ~70 N.
- Ngàm đối xứng đầu bo tròn: lực ấn vào ≈ lực rút ra.
- Lỗ ôm ống: khe 0.35/phía (người dùng muốn bù sai số ống + in; 0.2 là chật).
- Forma: `del()` nhầm phần cần giữ → dựng lại bằng biến đổi ngược từ bản xoay; xoay để render nên tạo part mới rồi xoá.

## 2026-12-05 · moc-tron-nho v1.0.0

- "Bản nhỏ hơn" = **thiết kế mới**, không phải thu hẹp bản cũ. Khi người dùng nói "phiên bản khác", hỏi kiểu dáng + cỡ trước.
- Biến thể khác hình dáng → tách thành sản phẩm riêng (người dùng yêu cầu), không nhét vào sản phẩm cũ.
- Chốt nghiêng 45° trên đế in phẳng: không support. Gốc chốt: chân loe `revolve` có bo lõm + bo lồi mép trên → không cạnh sắc.
- Forma: `cone`/`cyl` tâm ở giữa chiều cao — dùng `align_z0` hoặc tính tâm sau khi xoay; `[...] + [...]` nối list không được → sinh điểm bằng Python.

## 2026-12-05 · moc-treo-ao v1.0.0 (+ biến thể hẹp)

- **Hỏi tải và cách gắn trước khi tính.** Người dùng chọn VHB + 3 kg → mâu thuẫn vật lý (VHB 30×68 chỉ ~0.36 kg lâu dài):
  nói rõ ngay, nhựa vẫn thiết kế đủ 3 kg × SF3 nhưng ghi giới hạn thực tế là keo.
- Gia cố hiệu quả nhất ở gốc móc là **gờ đỡ bo lõm lớn (R12)** — tăng chiều cao tiết diện gốc 16 → 26 mm, ứng suất gốc giảm ~2.6 lần.
- Biến thể hẹp: **không chỉ thu hẹp** — giảm b phải bù bằng t (σ ∝ 1/(b t²)): t ×1.4 bù b ×0.5; thêm R uốn lớn và họng ngắn hơn.
- Bo gốc dưới cánh phải kết thúc ≤ điểm bắt đầu cung uốn, nếu không biên dạng có khấc (R14 > xa−PT gây bậc).
- **Không dùng `scale` theo một trục để đổi bề ngang** — méo vát 0.8 thành 0.8×0.4. Đùn lại biên dạng với chiều dày mới.
- Biên dạng phức tạp: sinh bằng script Python tham số (`src/gen_profile.py`) rồi dán vào `.forma`; lưu script cùng mã nguồn.

## 2026-12-05 · moc-dan-tuong (nháp)

- **Tìm khâu yếu nhất trước khi tối ưu hướng in.** Chi tiết dán keo: keo VHB chịu ~3 N lâu dài, lớp in PLA chịu hàng trăm N
  → tối ưu hướng in theo độ bền lớp là thừa; ưu tiên mặt dán phẳng (úp xuống bàn).
- **Render thử hướng in trước khi kết luận** — xoay nghiêng làm vòng treo giữa không trung, chỉ thấy khi nhìn ảnh.
- Tải tĩnh băng keo VHB (quy tắc 3M): ~0.45 kg trên 2580 mm² (4 in²). Dùng để chọn diện tích đế.
- Lỗ ngang in đứng: dùng hình giọt nước (đỉnh 45°) thay vì tròn.
- **Kiểm tra lực kéo xiên, không chỉ kéo thẳng.** Chân vòng mỏng theo một phương (6 mm) là điểm gãy khi dây kéo lệch;
  chân phải loe cả 2 phương (chóp cụt), đế dày hơn để giảm bong mép keo.
- Forma: `bevel(sharp, …)` trên khối đã boolean phức tạp → hỏng lưới (non-manifold, tự rollback). Bo cạnh ở **từng khối
  gốc trước khi ghép** (cyl + bevel rim rồi xoay; loft với đa giác bát giác; cut cone để vát miệng lỗ).
- **Vát phải đều**: chọn 1 kích thước (0.8 × 45°) cho mọi cạnh. Vát từng khối rồi ghép sinh khấc ở chỗ nối →
  dựng phần liền mạch (vòng + thân) từ **một biên dạng 2D** rồi `extrude2d | bevel(top_rim) | bevel(bottom_rim)`.

## 2026-12-05 · num-cua-nho v1.0.0

- Chi tiết đơn giản, không cơ cấu: hỏi 2 điều quyết định (cách gắn, cỡ) rồi làm một lần là đạt — không cần nhiều vòng.
- Núm dán keo: đế rộng hơn mũ (Ø26 cho mũ Ø20) để tăng diện tích bám; mặt dán phải là mặt tiếp xúc bàn in.
- Dạng tiện tròn (`revolve`) + mặt dưới mũ loe 45° → in không support.

## 2026-12-05 · hop-ban-le v0.1 → v1.0.0

### Quy trình
- **Tìm thiết kế thực tế trước khi vẽ.** Sáu vòng lặp (v0.1–v0.6) tự nghĩ ra kiểu "hốc + móc 90° + tay kéo";
  chỉ khi đọc code BoxKit/YAPP mới thấy hộp nhỏ thực tế không làm vậy. → Với cơ cấu mới: đọc 2–3 repo
  mã nguồn mở trước (GitHub đọc được; Printables/MakerWorld chặn tự động).
- **Viết quy tắc rồi phải chạy checklist thật.** Lần đầu có skill vẫn bỏ sót góc vào (43° → cứng tay),
  bo chân dầm, vát mép thành.
- **Hỏi kiểu cơ cấu khi có nhiều hướng hợp lý** (cánh dẻo / gờ tròn / khóa vali) thay vì tự chọn rồi sửa nhiều vòng.
- Mỗi vòng sửa phải **lưu bản trước vào `archive/`** — scratchpad bị xoá, v0.2/v0.3 đã mất.

### Kỹ thuật
- Lẫy cánh trên nắp: chiều dài dầm quyết định ε. Gờ đặt gần mép trên (L≈6) → ε ≈ 9% (gãy); hạ gờ xuống để L≈16 → 1.2%.
- Móc sâu hơn ⇒ ε tăng; muốn ăn sâu mà không quá giới hạn thì **giảm độ dày dầm** (2 → 1.6) hoặc tăng L.
- Bo chân dầm khi dầm sát thành (khe ~0.3): vát mép trên thành 1 mm để nhường chỗ, đắp tam giác 0.8 ở chân dầm.
- Mặt giữ 90° của móc trên nắp in úp = overhang ngang ~1.3–1.5 mm: in được nếu làm mát tốt; lớn hơn thì đổi kiểu.
- Hốc khoét trên thân in đứng: trần hốc là cầu (bridge) — in tốt; gờ lồi có mặt dưới vuông là overhang.
- Gờ định vị (lip) dưới nắp: người dùng thấy thừa với hộp có bản lề — bản lề + lẫy đã đủ căn tâm.

### Forma (công cụ)
- Không nạp file `.forma` trực tiếp: dán nội dung vào `eval`. Biến `_tmp` không giữ giữa các lần eval → dán lại định nghĩa.
- Kiểm tra trạng thái mở: `oo = lid | move(0,-yh,-zh) | rot(-110,0,0) | move(0,yh,zh)` rồi `clearance(body, oo)`.
- Mặt cắt: `intersect(box(2, ...))` lát mỏng ở x=0, render `view=right`. Lát rộng sẽ chỉ thấy mặt ngoài.
- Dùng `tx checkpoint/rollback` trước khi biến đổi tạm để render.
- `.blend` cần Blender (máy chưa cài).
