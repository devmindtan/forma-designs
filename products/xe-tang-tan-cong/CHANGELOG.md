# CHANGELOG — xe-tang-tan-cong

Mới nhất ở trên. Bộ phận có phiên bản riêng ghi `<bo-phan> vX.Y.Z`; không ghi = súng.

## Nháp sau vi-sai-kep v1.0.1 — 2026-12-20 (nhánh xe-tang-tan-cong/lo-truc-thep)
- Phản hồi in thử: mọi lỗ cho thép Ø3 quá chật, phải dùng lực mạnh. Lỗ vẽ Ø3.0 (ép) / Ø3.4, in FDM nhỏ đi ~0.2–0.3.
- Lỗ giữ thép → Ø3.3 (đẩy tay được, lỏng thì nhỏ keo), lỗ quay trên thép → Ø3.5. In lại 9 chi tiết: hành tinh, cần, cần trong, s1, s2, tay quay lái, tay cầm, 2 vách.
- Người dùng: bánh vàng (hành tinh) còn cứng → hành tinh thu nhỏ 3% (`TP=0.97`), răng trong vành phóng 3.2% (`RS` 1.022→1.032). Lắc trời–hành ±1.4°→~±2.7°; hành–vành chạm ở 2° giảm 1.27→0.25 mm³. In thêm 2 vành.

## vi-sai-kep v1.0.1 — 2026-12-18
- Phản hồi in thử: bánh trời ăn bánh hành tinh rất chật. Nguyên nhân: quỹ đạo hành tinh R15 đúng bằng khoảng tâm lý thuyết, cặp trời–hành chưa có khe.
- Bánh trời thu nhỏ 4% (`TS=0.96`, ~0.3 mm ở vòng chia): lắc tự do ±1.4° (trước: chạm ngay từ 1.5°). Chỉ in lại 2 bánh trời.

## v2.0.0 — 2026-12-17 — súng thiết kế lại (không lắp lẫn v1.x)
- Người dùng: v1.1.x chịu lực thì bánh răng khuyết nghiêng, nhảy răng, piston bị nhả trước khi qua băng đạn → "thiết kế lại toàn bộ, chỉ giữ chức năng".
- Piston kéo bằng **xe trượt** trong rãnh kín, giữ bằng **lẫy hãm** (bánh răng không giữ). Trục thép Ø3 đỡ **hai đầu**. Hành trình 25.5, ống đẩy dư 5.2 sau băng đạn.
- Dùng lại bánh kép v1.1.4, bánh răng tay quay, tay quay, núm cầm, băng đạn, đạn, nòng.
- Khung hộp số + thân trước in rời, bắt 4 vít; in không cần support. Chi tiết: [releases/v2.0.0](releases/v2.0.0/).

## v1.1.4 — 2026-12-16 — súng: bánh kép ăn sâu hơn với br (chỉ in lại banh_rang_kep)
- Người dùng: khi chịu lực, br bị đẩy xuống vì trục chỉ đỡ một bên, 2 răng lỏng rồi trượt.
- Bánh 12 răng của banh_rang_kep phóng 1.035 (đỉnh R10.87), ăn sâu thêm 0.37; giao nhau = 0. Đây là cách tạm; gối chặn hoặc đỡ trục br hai bên để sau.

## v1.1.3 — 2026-12-16 — súng: trục A êcu chìm + ống lót kẹp (in lại thân, bánh răng khuyết; in thêm ống lót)
- Người dùng: trục bánh răng khuyết (trục A) lỏng — vít M3 × 40 chỉ xỏ qua lỗ Ø3.4 trên thân, không bám vào đâu.
- Người dùng chỉ có vít đầu trụ (lục giác chìm), muốn êcu chìm một bên, bên kia siết được, trục không bị đẩy ra.
- **Êcu M3 chìm** trong hốc lục giác (giữa mặt 5.8, sâu 2.6) ở mặt -y thân; lỗ thân giữ Ø3.4.
- **Ống lót mới (`ong_lot`)** Ø5 / lỗ 3.4, dài 24.4: vít **M3 × 35 đầu trụ** xỏ từ phía hộp số, kẹp ống lót vào thân → trục cứng, không tuột. Bánh răng khuyết quay trên ống (lỗ Ø5.4); đầu vít nằm trong hốc Ø6.2 sâu 3.3 ở mặt bánh G4.
- Chỉ đỡ 1 bên được: bánh G2 36 răng (trục B) quét qua đầu trục A từ y 22.9.
- In lại: **than_sung**, **banh_rang** (khuyết), in thêm **ong_lot**. Kiểm: 903 cặp giao = 0 trừ ren vít vào nhựa (có chủ đích).

## vi-sai-kep v1.0.0 — 2026-12-16 — hộp vi sai kép quay tay (bản đầu)
- 2 bộ hành tinh (12/12×3/36 trong + 44 ngoài, m1.25), tay quay đỏ chạy thẳng, tay quay xanh lái. Vòng bi phổ thông 2×608ZZ, 7×623ZZ, 1×695ZZ; trục thép Ø3.
- So với nháp: đế tách khỏi vách phải (bắt 4 vít M3×12); tay quay lái dời lên, cách bàn 5.5; tay quay đỏ in rời, lắp vào đầu lục giác trục đẩy; S1/S2 bỏ gờ treo (vát 45°) để in không support.
- Kiểm: 1275 cặp giao = 0 (trừ ép thép); siết thêm 0.25 không kẹt; quét tay quay 12 góc = 0. Chi tiết: [releases/vi-sai-kep/v1.0.0](releases/vi-sai-kep/v1.0.0/).


## Nháp khung xe — 2026-12-16 (nhánh `xe-tang-tan-cong/khung-xe`)
- Thân dưới mới cho JGA25-370 encoder + TB6612 + ESP32 thứ 2; dùng lại bánh, xích của trinh sát v2.1.0. Chi tiết: [docs/ke-hoach-khung-xe.md](docs/ke-hoach-khung-xe.md).

## v1.1.2 — 2026-12-15 — piston trơn, ống đẩy in rời (in lại piston, nút xi lanh; in thêm ống đẩy)
- Người dùng: piston chật, ống có răng cạ vào vỏ xi lanh; lòng chứa lò xo thì ổn; đế đỡ lò xo cần dày hơn.
- Đầu piston Ø17.7 → **Ø17.4** (khe 0.15 → 0.3/bên). **Váy có răng Ø17.2 → Ø16.6** (khe 0.4 → **0.7**/bên), cả đoạn nối dài. Lòng váy giữ **Ø14.6**; váy dày 1.0.
- **Thanh răng + răng rộng 6 → 5.2** (khe 0.2 → **0.6**/bên trong rãnh 6.4).
- **Đĩa đế lò xo** trên nút xi lanh dày **1.5 → 2.5** (dày về phía sau, mặt tựa lò xo giữ nguyên).
- **Vành đầu piston Ø17.4 → Ø17.0** (khe 0.5/bên) để không cạ thành; rãnh O-ring giữ nguyên → O-ring vẫn ép 18 %, buồng nén kín.
- **Ống đẩy tách rời** (`ong_day`, chi tiết mới): trụ **đặc** Ø6 dài 28.8, chốt Ø4 dài 4.3 **dán** vào lỗ Ø4.3 sâu 4.6 trên mặt piston. Bỏ lỗ dọc Ø3 và 2 lỗ ngang Ø1.2; thay bằng **2 rãnh dọc 1.0 × 0.8** trên/dưới thân trụ để hơi vẫn qua gioăng đầu xi lanh ra nòng. In nằm ngang.
- In lại **piston (5)**, **nút xi lanh (6)**, in thêm **ống đẩy**.
- Kiểm: piston, ống đẩy, nút xi lanh kín 1 khối; giao với mọi chi tiết = 0 ở vị trí lùi; piston + ống đẩy ở vị trí tới với xi lanh, nút xi lanh, thân, nắp = 0.

## v1.1.1 — 2026-12-15 — trụ + núm giữ lò xo cóc (in lại vỏ hộp số, cần cóc)
- (Sửa thẳng vào v1.1.1) Vấu đầu nắp thân **tách thành `vau_nap` (20)**: ngàm 4.1 × 6.6 × 1.5 dán vào hốc 4.2 × 6.8 sâu 1.5 trên nắp, mặt trên phẳng.
- (Sửa thẳng vào v1.1.1 theo yêu cầu người dùng) Trụ lò xo cóc **tách thành chi tiết rời `tru_lo_xo` (19)**, chân dán vuông 4.4 × 5.8 nguyên diện tích, chỉ vát 1.2 đầu ngoài, chốt Ø2.4 × 1.5 vào lỗ Ø2.8 sâu 1.8 trên vỏ hộp số, dán keo.
- Trụ tựa lò xo cóc trên vỏ hộp số: hạ xuống và dời vào trong (tâm x 14, z 13.1, 4 × 8.6 × 5.4), nằm **trọn trong biên dạng vỏ**, chân vuông bám kín mặt vỏ (trước đó chìa ra ngoài mép xiên, chỉ bám một phần). Lò xo cóc dài ~8.
- Cần cóc (đỏ): thêm **núm Ø2.4 dài 2.5** ở mặt đối diện trụ, xỏ vào lòng lò xo Ø4 → lò xo không tuột khi lắp và khi ấn.

## v1.1.0 — 2026-12-15 — xi lanh kín, lắp được piston (không lắp lẫn v1.0.x)
- **Sửa lỗi xì hơi + không lắp được piston:** v1.0.x có khe thanh răng ở đáy xi lanh chạy tới x −4, nằm **trước** giooăng piston khi lên đạn → khí thoát qua khe suốt 16 mm đầu hành trình; khe còn bị vách kín 4 mm ở đuôi nên không luồn piston vào được.
- Dời xi lanh, nút xi lanh, đầu + váy + ống đẩy piston, nòng, băng đạn lên trước 20 mm; thanh răng + hộp số giữ nguyên. Khe xi lanh chỉ còn x −38…−5.6, **hở ra đuôi** để luồn thanh răng; luôn nằm sau giooăng (−4.5 khi lùi hết).
- Nút xi lanh khoét rãnh cho thanh răng chạy qua. Thân dài thêm 20 ở phía trước, nắp thân dài 92.
- **Thứ tự lắp không vướng** (kiểm bằng thả cụm từ z +25 xuống 0 và trượt bánh răng theo trục y, giao = 0 mọi bước):
  1. Luồn piston vào xi lanh từ đuôi (thanh răng theo khe), bỏ lò xo, cắm nút → được **cụm xi lanh**.
  2. Thả cụm xi lanh từ trên xuống thân, piston ở vị trí tới (chưa có bánh răng nên thanh răng không vướng). Ống đẩy lọt qua **khe 6.8 mới** trên vách trước.
  3. Luồn bánh răng khuyết từ mặt +y theo trục vào lỗ Ø22 (răng trượt vào giữa các răng thanh răng), xỏ vít trục A.
  4. Nắp thân (dài tới x 30.4 + vấu 2 × 6.6 bịt khe).
- Ống đẩy ngắn 1.5 (mũi tới x 48.5) để không đâm vách trước giếng băng đạn khi thả.
- **O-ring 6×2 đầu xi lanh dễ lắp:** rãnh kín trong lỗ → hốc mở ở mặt trước đầu xi lanh (Ø9.4 sâu 2.7); thả O-ring vào từ phía trước, vách thân giữ lại (khe 0.3).
- **Thanh răng chắc hơn:** váy piston kéo dài ra sau tới x −31.5 (dài 45) → thanh răng bám suốt 26 mm thay vì 7.8 mm. Xi lanh dài lại −56…21.5; nút xi lanh có trụ Ø6 + đĩa đế lò xo Ø12.6 thụt vào trong váy (lòng Ø14.6), lò xo giữ nguyên.
- Không lắp lẫn với v1.0.x (thân, nắp, xi lanh, piston, nút xi lanh).

## v1.0.1 — 2026-12-15 — tay quay + núm cầm rời
- Lắp lẫn với v1.0.0, chỉ in lại tay quay + núm.
- Núm cầm **rời** (`num_cam`), quay tự do quanh vít M3×16 vặn vào trụ ren Ø2.7 ở đầu cánh tay quay; khe 0.2 dưới núm, đầu vít chìm trong hốc Ø6.2.
- Tay quay làm lại cho liền mạch: cánh **thon** từ đầu Ø14 (ôm trục) về đầu Ø10 (chân núm), bo vát 0.8; núm hình trống Ø8.8 cao 12 (thay khối hộp + trụ trơn).

## v1.0.0 — 2026-12-15 — súng xoay tay
- Phát hành module súng xoay tay (nhánh `xe-tang-tan-cong/sung-tay`). 17 chi tiết in.
- Rà lắp ráp trước khi phát hành:
  - Vỏ hộp số kín 2 mặt nhốt bánh răng → vỏ hở mặt sau + **tấm lưng rời** dày 0.95, lỗ Ø22.6 để luồn bánh răng khuyết.
  - Tay quay liền bánh răng nằm 2 bên vách hộp → **tay quay rời**, cắm đầu lục giác 8.
  - Trụ trục tay quay chuyển từ vỏ hộp số sang mặt thân. Vít cóc M3×30, vít tay quay M3×30.

### Quá trình nháp
- **Bản xoay tay có hộp số**: giữ hộp số 2 cấp 4.5:1 của bản servo, thay servo bằng **tay quay** (dài 18, chốt cầm Ø7) trên bánh răng 12 răng m1.25. Lực tay ~1 kg, xoay ~1.4 vòng mới lên đạn xong.
- **Bánh cóc** 18 răng trên trục tay quay, ngoài mặt hộp số + **cóc giữ** (cần đỏ, trục là vít hộp số x 26, lò xo bút bi Ø4×9). Ấn đầu cần về phía sau để bắn; tay quay quay ngược khi bắn.
- Bỏ servo, công tắc hành trình, 2 tai bắt vít servo trên hộp số; thêm trụ ren Ø2.7 trên tấm lưng hộp số làm trục tay quay (vít M3×28).
- Đạn: lỗ đuôi Ø6 → **Ø4 sâu 3**, nhỏ hơn mũi ống đẩy Ø6 để ống đẩy không chui vào kẹt đuôi đạn.
- Thử kéo-núm-lẫy-trượt lưu ở `archive/v0.3_keo-num.forma` (không dùng).

## Nháp — 2026-12-12
- O-ring theo hàng đã mua: đầu piston **14 × 2.4** (rãnh đáy Ø14.1, rộng 3), đầu xi lanh **6 × 2** (rãnh Ø9.3, rộng 2.6), ép ~18%. Lò xo băng đạn **0.5 × OD7.3**: thêm núm định tâm Ø5.8 cao 1.5 dưới nắp băng và trên miếng đẩy đạn.
- Bịt thêm (kiểm tra 6 hướng tô đỏ bên trong): nắp kéo tới x 8 che khe trước băng đạn; đáy trước hạ xuống -19 tới x 9 (đầu xi lanh không còn lòi ra dưới, mặt vát không thủng rãnh piston). Chỉ còn lỗ luồn dây công tắc ở đáy (cố ý).
- Bịt kín: vỏ hộp số thêm tấm lưng (y 15..15.95) áp vào thân, chỉ chừa lỗ Ø11.2 cho moay-ơ trục A; vách vỏ dày 2 (trước 1.4); các bánh răng hộp số dời ra 0.4 cách tấm lưng. Bầu dưới thân nới rộng (x -44..-12, đáy -41) để hốc bánh răng không ăn thủng mặt vát.
- Làm gọn hình dáng: thân súng theo biên dạng ôm sát bên trong (bỏ khối thừa dưới xi lanh và trước băng đạn, chỉ giữ bầu dưới cho bánh răng + công tắc), vát mép 1 đều; vỏ hộp số ôm theo hình các bánh răng (bao lồi), 3 điểm bắt vít dời vào chỗ có thân; nòng thon Ø10 có gờ chân + đầu nòng 2 rãnh; khoét chỗ đầu vít nắp.
- **Hộp số 2 cấp 4.5:1** (`hop_so`, `banh_rang_kep`, `banh_rang_servo`) bên +y: servo P1 12 răng m1.25 → G2 36 răng m1.25 + P3 12 răng m1.5 (bánh răng kép) → G4 18 răng m1.5 liền bánh răng khuyết. Servo MG90S 360 kéo được lò xo Ø13 dây 1.5 (~6 kgf·cm ở bánh răng khuyết); ~2.5–3 s/phát. Bánh răng khuyết + G4 quay trên vít M3 × 40, bánh răng kép trên vít M3 × 20; hộp số bắt 3 vít M3 vào thân, servo bắt mặt ngoài hộp số. Đã canh pha răng, không va chạm.
- Cảnh lắp ráp thêm vật tư không in: lò xo piston (xoắn thật), lò xo băng đạn, O-ring piston 14×2 + O-ring đầu xi lanh 6×1.5, 4 vít M3 × 8 nắp, 2 vít servo M2 + vít giữa trục servo; servo + công tắc hành trình đã có.
- Sửa bánh răng: phần khuyết cắt đúng giữa khe răng (hết mảnh răng nhọn thừa), giữ 4 răng nguyên; công tắc hành trình chuyển xuống dưới bánh răng, vấu trên bánh răng gạt ở 110° (răng còn ăn chắc, mũi ống đẩy đã lùi qua băng đạn); ống đẩy ngắn 2 mm.
- **Nháp 2 — piston nén khí, bắn từng viên, servo 360:** xi lanh Ø18 + piston gioăng O-ring 14×2, ống đẩy Ø6 liền piston vừa đẩy đạn vào nòng vừa dẫn khí; đạn mới có váy Ø7.5 kín nòng Ø7.7; servo quay liên tục 360 (MG90S/FS90R) quay bánh răng khuyết m1.5, công tắc hành trình dừng servo ở trạng thái lên đạn sẵn → bấm là bắn ngay 1 viên. Xi lanh in riêng (in đứng cho lòng tròn nhẵn).
- Tạo sản phẩm, kế thừa khung từ `xe-tang-trinh-sat` v1.2.0.
- Nháp 1 cơ chế bắn (`src/sung.forma`): piston lò xo + bánh răng khuyết 12 răng m1.5 (giữ 4) trên motor N20, 1 vòng = 1 phát, kéo 17 mm (đã kiểm ăn khớp 0–108°); băng đạn 5 viên tự nạp (2 môi giữ, lò xo đẩy), nòng Ø7.6 dài 75, viên đạn riêng Ø7 × 13 đáy khoét lõm.
