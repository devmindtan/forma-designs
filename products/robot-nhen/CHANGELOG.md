# CHANGELOG — robot-nhen

## v1.6.0 — 2026-12-28

`releases/v1.6.0/`. Chưa in thử.

In lại **than, san_mach, san_pin**. Nắp vòm và chân không đổi.
- **Xếp lại mạch** (người dùng: PCA9685 cắm dây không đủ chỗ, tận dụng chỗ trống, không để mạch trên lưng pin): bản cũ chừa 12 mm cho PCA9685 (chưa tính đầu cắm), nay 21.5 mm trên mặt bo. Hàng chân cắm đưa ra ngoài hộp pin, san_pin có khe 60 × 14.9; XL4015 dời xuống khoảng rỗng giữa 4 servo; BMS lên 4 trụ trên ESP32; MP1584 cạnh MPU6050. San_pin cao thêm 3.4, nắp vòm còn dư > 1.5. Cỡ PCA9685, BMS, XL4015, MP1584 là GIẢ ĐỊNH.
- **Khe vòm nhỏ của servo xoay** (người dùng: đầu servo không tròn, cạnh vòm trục còn 1 vòm nhỏ, tổng dài 14.5): lỗ đáy thân từ tròn Ø12.8 thành lỗ khóa, chừa tới 9.3 mm tính từ trục, rộng 7.4, khe 0.7/phía. Bản cũ cấn 23 mm³ mỗi servo. Đùi, gá hông, má đã có sẵn chỗ trống. Bán kính vòm nhỏ 3.0 là GIẢ ĐỊNH.
- **Nới khớp xoay hông** (người dùng in thử: chật): vành tròn dưới đáy Ø28.8 → Ø27.6, khe với lòng gá hông 0.4 → 1.0/phía. Vành ngắn 0.5 nên khe đứng dưới vành 0.3 → 0.8. Đáy thân vẫn phẳng, cách mép gá hông 0.3 như cũ (đã thử rãnh lõm 0.5, người dùng không cần). Gá hông giữ nguyên.
- **Rà khe hở**: đẩy từng linh kiện lệch 0.29 ra 4 phía. Khối đỡ mạch sạc hẹp 17 → 16 (trước cách tai servo xoay 0.2). Mọi khe ngang trong thân và nắp ≥ 0.3, trừ góc mạch sạc với vách ngoài khoảng 0.25 (phía cổng tì ra ngoài).
- **3 gờ đỡ sàn mạch**: mặt dưới xiên từ vách ra (45–48°), không cần support. Gờ phía cổng USB-C xiên ngắn hơn để chừa mạch sạc; đưa mạch vào phải nghiêng khoảng 15° (trước 10°).

## v1.5.0 — 2026-12-25

`releases/v1.5.0/`. Không đổi kích thước chân. Chưa in thử.

- **Tách má sau đùi** thành miếng riêng `ma_dui_sau` (người dùng: cắt rời cho dễ in, có khấc như bên kia, dán keo, không cần ốc). Khấc bầu dục 5.2 × 10.2 cao 4 trên má, hốc sâu 4.4 trong đùi, khe 0.3/phía. Miếng đối xứng: **1 file in × 4** cho cả chân trái và phải.
- `dui` in úp miệng hốc servo xuống bàn, nằm phẳng, hết phần nhô cần support cao bên dưới; support trong hốc servo vẫn cần. Hình sau khi dán giống v1.4.2, lắp lẫn với mọi chi tiết v1.4.2.

## v1.4.2 — 2026-12-24

`releases/v1.4.2/`. Không đổi kích thước chân. Chưa in thử.

In lại so với v1.4.1: **ga_hong, dui, san_mach** (cang_chan, ma_cang, ma_dui, than, nap_vom... giữ được).
- **Hốc servo sâu thêm 2.3 mm** ở đùi và gá hông (người dùng in thử: servo nhô khoảng 2 mm). Thân SG90 thật cao khoảng 24.2 (tổng 32 tới đỉnh trục), thiết kế cũ dùng 22.7. Servo nay tựa bằng tai lên bậc bắt vít, đáy hốc hở 1.2.
- Gá hông dày thêm 2.3 về phía sau, chữ U của đùi rộng theo. Mặt ngoài đầu gối đùi giữ nguyên nên cẳng không đổi; đáy hốc gối còn 1.9 mm, vít trục gối **M3×6 → M3×5**.
- **san_mach**: 4 lõm sâu 1.4 ở mặt dưới (còn 1.0) cho lưng servo xoay, vì servo cao hơn thì đội sàn 0.3–0.7 mm.

## v1.4.1 — 2026-12-24

`releases/v1.4.1/`. Không đổi kích thước chân.

**Phản hồi in thử (2026-12-24):** hốc servo ở đùi nông khoảng 2 mm; gá hông cùng lỗi, chưa in lại thì đừng in hai món này.

Rà vít và linh kiện sắp mua theo yêu cầu người dùng. In lại so với v1.4.0: ga_hong, dui, ma_dui, ma_cang, than, san_mach, nap_vom.
- **Bỏ vách mỏng** (người dùng chỉ ra ở đầu tròn đùi): rãnh luồn dây và khe tai servo khoét sát mặt ngoài, sót vách 0–0.2 mm ở đùi và gá hông. Rãnh nay cách mặt ngoài 1.3 mm, miệng khe tai cắt thông ra ngoài; vành gá hông không còn bị xén 0.2; san_mach bỏ 1 lỗ dây sát lỗ lớn (vách 0.16).
- **Hốc càng servo sâu dư 2 mm**: đỉnh moay-ơ thật cao 9.5 mm so với mặt servo (đo trên ảnh càng thật, khớp chiều cao 32 mm của trang bán), bản cũ để 11.5 do nhầm đường kính 7.5 thành chiều cao. Bản cũ xiết vít tâm là chi tiết bị kéo cạ vào servo. Hốc nay sâu tới 9.5.
- **Má đùi**: nhựa dưới đầu vít tâm 0.5 → 2.0 mm.
- **Công tắc** dời 152° → 162°: vị trí cũ đâm vào servo xoay (161 mm³). Thêm mặt phẳng 21.8 mm trên thành cong cho viền công tắc áp sát.
- **Cổng USB-C**: lỗ rộng thêm 0.6, dịch 0.3 (ảnh trang bán cho thấy cổng lệch tâm bo khoảng 0.6).
- BMS theo HX-2S-JH20 (chừa 50 × 23 × 3.5), dời MP1584. Lỗ mắt khe 0.15 → 0.3.

## v1.4.0 — 2026-12-23

**ĐỪNG IN v1.4.0** (phát hiện 2026-12-24): hốc càng sâu dư 2 mm ở cả 3 khớp, công tắc đâm servo xoay, má đùi mỏng 0.5 mm dưới vít tâm; bảng vít thừa 4 × M2×8 "cột mạch". Đã sửa ở v1.4.1.

Đổi cơ cấu chân → MINOR. `releases/v1.4.0/`. Không lắp lẫn thân / sàn mạch / ga_hong / dui / ma_dui / cang_chan / ma_cang / dem_chan với v1.3.0. Mẫu cẳng "lưỡi vát" 113 mm đã thử, người dùng không chọn: `archive/v1.3.1-nhap_cang-luoi-vat.forma`.

- **Gá hông gọn, đùi dài**: servo đùi lật ngược (trục ra ngoài); trục đùi cách trục hông 28 → 24 mm, hạ 3.8; đùi 60 → 68 mm. Lỗ vít tai trong không còn đâm vào lỗ vít tâm càng hông. Dây ra bằng giếng đứng ở đầu ngoài, thành 2 mm.
- **Thanh ngang đỡ tai servo phía ngoài** ở gá hông + đùi (người dùng: "chỉ bắt vít 1 bên"): rãnh luồn dây trước đây ăn hết nhựa dưới tai này (đo: 0% nhựa quanh vít) → thanh dày 6.5, vít M2 × 8, bắc liền hết bề ngang hốc (người dùng: không cần chừa rãnh dây); nay 4 lỗ vít đều ≥ 94% nhựa ôm quanh. Lắp: luồn đầu cắm + dây trước, rồi ấn servo.
- **Khớp xoay trên vít M3** (người dùng nhắc: phía gá là chỗ xiết ốc, phía xoay lỗ phải rộng): lỗ má sau cẳng Ø3.6 nay thông hết (trước còn bịt 1.6 mm → vít ăn ren ghì khớp). Vít trục gối **M3 × 10 → M3 × 6** (M3 × 10 đâm lưng servo 2.2 mm); mặt tì vít đùi lùi 0.5, má sau đùi dày 4.6 → vít M3 × 6 cách servo 0.34 (trước chạm 0.16).
- **Cẳng thân giáp** (người dùng: chữ U "như cây nạng"): một khối liền, nhìn ngang là một nét cong từ vòng gối xuống mũi (người dùng: bản trước "như bị xén", mặt trong "quá thô"), cạnh bo tròn, hốc servo R25.5 khoét vào trong, khe giảm khối; dài 87 mm như cũ.
- **Mặt trong cẳng** (người dùng: vướng biên độ): nằm ngoài đường đùi quét, gối gập tới 80° (trước chạm từ ~60°).
- **Mũi chân (PETG)** liền dáng cẳng thay đệm tròn Ø14; khe 0.3/phía, chấm keo khi lắp.
- **Má cẳng**: vít M3 × 16 dời ra ngoài 12 mm (tránh đùi), ăn ren 10.7 mm; then bầu dục quanh vít và đệm giọt nước ôm kín tay càng, hở 0.3/phía. Càng servo gối lắp chếch 30° ra ngoài so với trục cẳng.
- **Thân + càng servo** (gộp trước đó): hốc càng theo tay dày 2, khóa bằng vít tâm; vành khớp hông R19; servo xoay bắt vít M2 vào đế; sàn mạch bắt 3 vít M2; lỗ công tắc theo bản vẽ NSX 19.1 × 6.9; hộp pin 73.2 × 40.5 × 20; 3 lỗ dây bầu dục đáy thân.
- Lab: XF 64, đùi 68, bán kính mũi 5, khối lượng cẳng 22 g (ước tính).

| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Không va chạm mới | giao từng cặp, 7 tư thế (còn càng–servo, vít ăn ren: cố ý) | Đạt |
| Biên độ gối (đùi -30°) | quét -100°..90° | Đạt -100..80°; 85° chạm gá hông |
| Biên độ đùi | quét -100°..80° | Đạt -80..80°; -90° chạm thân |
| In được | 19 file, mỗi file 1 khối, kín | Đạt |
| Đi trong lab | `test/nhen_test.ts` (phẳng, dốc, bậc, cầu thang) | Chạy hết, không lỗi; servo có lúc chạm 100% tải |
| Vừa đồ thật | in thử | Chưa |

## v1.3.0 — 2026-12-23

**Lỗi đã biết của v1.3.0** (phát hiện sau, đã sửa ở v1.4.0): khớp gối — khoan thông lỗ má sau cẳng Ø3.6 và dùng vít M3 × 6 thay M3 × 10 (M3 × 10 đâm vào lưng servo gối).

Dùng càng servo có sẵn thay trục then hoa in liền (đổi cơ cấu → MINOR). Không lắp lẫn ga_hong/dui/ma_dui/cang_chan/ma_cang/thân/sàn với v1.2.0. `releases/v1.3.0/`.

Phản hồi người dùng (in thử): trục then hoa in ra Ø4.9 < 5, chật; servo không nhét vào hốc được vì vướng dây; khuyên giữ dây in khó.
- **Bỏ trục then hoa in liền, dùng càng 1 tay có sẵn của SG90** cho cả 3 khớp (hông, đùi, gối): mỗi chi tiết có đế ôm càng, hốc tay càng (+0.4/phía), 2 lỗ mồi Ø1.5 cho vít tự ren đi kèm servo, lỗ Ø5.4 xuyên tâm để vặn vít tâm. Càng đo thật (người dùng): moay-ơ Ø7.5 cao 7.5, dài tổng 21.5, đầu Ø5, tay càng bắt đầu cách đáy moay-ơ 2; GIẢ ĐỊNH: dày tay 1.6, đáy moay-ơ tựa z 4 trên mặt servo. Moay-ơ xuyên lỗ Ø8.2. Khớp hông: tay càng hướng ra ngoài; vành đáy thân gọt 0.5 cho tay càng quay qua.
- **Dây SG90 ra ở đầu GẦN trục** (người dùng): khe thoát dây + **rãnh luồn khi lắp servo 9.5 × 4.5** (lọt đầu cắm) chuyển sang đầu gần trục (ga_hong, dui).
- **Gá hông: dây thoát LÊN mặt trên** (trước xuống đáy) → đi khuất dưới đáy thân vào lỗ dây thân; không gì nhô dưới đáy (nằm nghỉ không cấn).
- **Khuyên giữ dây → kẹp dây in rời** (`kep_day`, in × 4, nằm nghiêng không support), cắm vào hốc nông 0.8 trên đỉnh vòm đùi rồi nhỏ keo. Bỏ kẹp dưới gá hông.
- **Má đùi, má cẳng làm giống gá hông** (người dùng): bỏ đế nổi, má dày phẳng tới sát càng, hốc tay càng khoét thẳng vào mặt (in mặt ngoài xuống, hốc hướng lên, không support). Rãnh luồn dây hộp servo gối khoét thông (trước còn vách mỏng).
- **Má bắt vào cầu nối bằng 1 vít M3** (trước 2 vít M2.5, lỗ chồng nhau): má đùi M3 × 12, má cẳng M3 × 16; **gờ bầu dục chống xoay** 10.2 × 5.2 cao 1.5 trên đầu cầu nối, hốc +0.2 trong má.
- **Đầu vít M3 trục xoay phụ chìm** trong má sau (hốc Ø6.2 sâu ~2.3): đùi M3 × 6, gối M3 × 10.
- **Khe hở lắp ghép ≥ 0.3/phía** (người dùng): gờ chống xoay, hốc kẹp dây, lỗ M3 Ø3.6, hốc đầu M3 Ø6.2, ray + khối chặn mạch sạc, rãnh khóa nắp (đáy), đệm chân ôm mũi cẳng (trước khít 0), lỗ M2.5 sàn Ø3.1. Lỗ mồi vít tự ren giữ nhỏ có chủ ý.
- **Vành khớp hông R17.5 → R20.6** + côn 45° dưới vành (tay càng dài 21.5 trước khoét thủng vành).
- **Vít M3 trục xoay phụ** vẽ vào mô hình (đùi: M3 × 8 — trước dài, đâm servo 2 mm).
- **Lỗ dây sàn**: sàn pin 8 lỗ 12 × 6 quanh mép (lấp lỗ cũ bị hộp pin che); sàn mạch 8 lỗ R42 (tránh khía khóa nắp) + thu lỗ cũ còn nửa không bị PCA9685 che.

| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Không va chạm | giao từng cặp, 8 tư thế gồm nằm nghỉ (chỉ còn càng–trục servo: cố ý) | Đạt |
| In được | 19 file (thêm kep_day), mỗi file 1 khối, kín | Đạt |
| Càng thật vừa hốc | theo số đo người dùng | Đạt trên mô hình; chưa in thử |

## v1.2.0 — 2026-12-23

Không lắp lẫn thân/nắp/sàn với v1.1.0 (khóa nắp, gờ đỡ, cổng sạc). Chân lắp lẫn được trừ má trước cẳng. In toàn bộ PETG. `releases/v1.2.0/`.

- Má trước cẳng: bỏ gờ lưỡi liềm (vòng R11 lòi 3.15 mm vào trong má), nối moay-ơ bằng trụ Ø11.
- **Nắp vòm khóa xoay** (trước chỉ đặt chồng, không giữ): 3 đoạn váy + vấu trên nắp, 3 rãnh chữ L trong thành thân, xoay 15°. Thêm 3 gờ đỡ san_mach (trước không có gì đỡ).
- **Sạc + công tắc + nguồn đủ theo mạch firmware**: lỗ USB-C và công tắc ở phía sau thân, ray giữ mạch sạc; XL4015 trên san_pin (hộp pin dịch +2.5 y); BMS + MP1584 trên nắp hộp pin. Vấu khóa nắp dời sang 0/120/240° để trống phía sau. Kiểm: giao 39 cặp trong thân = 0, công tắc không vướng chân ở 5 tư thế xoay hông.
- Công tắc: thử nút nhấn tự khóa 12 × 12 + núm nối dài, rồi **quay lại công tắc bập bênh 6 A** (người dùng 2026-12-23). Cổng USB-C bằng mặt ngoài thân, lỗ vừa cổng + 0.3; mạch sạc đỡ bằng 1 khối có gờ chặn.

| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Không va chạm chân | quét 7 tư thế | Đạt |
| Nắp lắp/khóa được | giao nắp–thân–sàn ở 0°, −7.5°, −15°, nhấc 3 mm | Đạt (0) |
| 1 khối | thân, nắp, sàn mạch, má cẳng | Đạt |
| Vỏ còn lại sau rãnh | 55 − 53.9 = 1.1 mm ≥ 0.8 | Đạt |
| In thử | — | Chưa |

## (gộp vào v1.2.0) — 2026-12-22

- Vật liệu: toàn bộ in **PETG** (thay PLA; đệm chân thay TPU — thêm cao su/ống co nhiệt ở mũi để bám). Chưa đổi hình học.

## v1.1.0 — 2026-12-22

Không lắp lẫn với v1.0.x (chân thêm má trước rời). `releases/v1.1.0/`.

- Mạch chính đổi sang **ESP32 WROOM D1 mini** 39 × 30 (số người dùng đo): khung giữ in liền trên san_mach, khe 0.5/phía, hở đầu USB-C.
- Tách **má trước** khỏi đùi (`ma_dui`) và cẳng chân (`ma_cang`): ấn thẳng vào trục servo rồi bắt 2 vít M2.5 × 12 vào cầu nối (đổi sang vít người dùng có sẵn; sàn pin M2.5 × 6). Thân đùi/cẳng in nằm trên má sau; phần treo đùi 1460 → 790 mm². Chân phải lật gương sau khi xoay hướng in (trước bị lật mặt, treo 1430 mm²). 18 file in.

| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Lắp được vào trục servo | má trước ấn theo trục, không bị má sau chặn | Đạt (đã tách) |
| Không va chạm | quét 7 tư thế, gồm 2 má mới | Đạt (0) |
| 18 file in 1 khối | tách thành phần STL | Đạt |
| In nằm phẳng | diện tích treo: đùi 790, má 37–53 mm² | Đạt |
| Linh kiện / in thử | — | Chưa |

## v1.0.2 — 2026-12-22

- Khớp gối: mọi mặt tròn (hộp servo gối, má càng trước/sau, vòng đỡ) đồng tâm trục gối, cùng R11 — hết bậc khuyết do hộp servo R9 lệch tâm 6.5. Khớp hông: 2 má đùi cùng R10.
- Đùi + cẳng chân đổi hình: **không lắp lẫn với v1.0.1** (in lại cả bộ chân).

| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Không va chạm | quét 7 tư thế | Đạt (0) |
| 14 file in 1 khối | tách thành phần STL | Đạt |
| Mặt tròn ở khớp liền, đồng tâm | render 4 góc chân lắp | Đạt |
| GLB lắp ráp đủ | đếm node | Đạt (41) |
| Linh kiện mua / in thử | — | Chưa |

## v1.0.1 — 2026-12-22

- Sửa file in thân (thiếu hốc servo, lỗ dây, gá do xuat_in chỉ lấy dòng đầu) — **không dùng file thân v1.0.0**.
- GLB/STEP lắp ráp đủ 41 chi tiết (v1.0.0 thiếu cờ `--scene`, chỉ có nắp vòm).
- Mối nối: đầu vòm đùi gọn trong cầu nối; gốc cẳng chân gọn trong cầu nối; bỏ khe dây cũ ở gá hông; khuyên đùi dời khỏi khe thoát dây.

| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Không va chạm | quét 7 tư thế | Đạt (0) |
| 14 file in 1 khối | tách thành phần STL | Đạt |
| Mối nối không lòi góc | render 4 góc từng chi tiết | Đạt |
| GLB lắp ráp đủ | đếm node | Đạt (41) |
| Linh kiện mua / in thử | — | Chưa |

## v1.0.0 — 2026-12-22

Bản phát hành đầu tiên (gộp toàn bộ nháp dưới đây). Chưa in thử.

- Khuyên giữ dây in liền: 1 trên vòm đùi, 1 dưới gá hông (lỗ 9.5 × 4.5, đầu cắm luồn qua, dây không tuột). Quét va chạm 7 tư thế = 0; 14 STL 1 khối.
- Đường dây: khe thoát dây 6.5 × 6.5 ở hộp servo đùi (ra mặt dưới gá hông) và servo gối (ra mặt trên đùi); 8 lỗ ô-van 13 × 7 ở đáy thân (2 dây + đầu cắm lọt). Nới khe hở cho máy in sai số lớn: hốc servo 0.3 → 0.4/phía, lỗ quay M3 Ø3.4 → 3.6, lỗ M2 Ø2.3 → 2.6, then hoa lỗ còi +0.15 bán kính. Quét va chạm 6 tư thế = 0; 14 STL đều 1 khối.
- Thân tròn + vòm, 4 chân nhện cong, 12 SG90. Khớp xoay hông có vành ôm cổ đáy thân (khe ngang 0.4, mặt tì 0.3).
- Mạch + pin 2 tầng trong vòm (san_mach có 4 cột, san_pin). Tư thế nghỉ hạ thân sát đất.
- File in 10 loại chi tiết (`work/in/stl|3mf`), ảnh tách rời lưới có số.

| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Không va chạm (đứng + nghỉ) | pairs2: 126 / 104 cặp | Đạt (0) |
| Mỗi file in 1 khối kín | tách thành phần STL | Đạt (10/10) |
| In được | oh.py diện tích treo | Đạt có support: vòm, ga_hong, dui |
| Kích thước linh kiện mua | bản vẽ / đo | Chưa — GIẢ ĐỊNH |
| In thử | — | Chưa |
- Hộp servo bọc kín cả thân servo + tai (trước lòi cạnh và tai ra ngoài), servo lắp từ phía trục, khe luồn dây ở đầu hộp. Kiểm va chạm 5 tư thế chân: 0.
- Dùng hộp pin 2×18650 có sẵn (GIẢ ĐỊNH 77×41×21): san_pin có khung giữ + 2 khe quai; vòm cao thêm 8 mm.
- Bỏ còi servo: trục custom (moay ơ Ø11 in liền, lỗ then hoa 21 răng GIẢ ĐỊNH Ø4.9, vít M2 tâm). Cẳng chân: đoạn cuối 38% thẳng, đứng thì thẳng đứng. Nghỉ: đùi −6°, gối −70°.
- Chân phải = gương chân trái (hết kiểu chong chóng); file in tách _trai/_phai.
- Trục nâng đùi dời ra ngoài mép thân (cách trục xoay 28 mm, trước 10): biên độ hông −85…+30° (trước −70…+10), xoay hông ±50° (trước ±25…35°), gối −100…+100° (trước ≤ 80°). Gá hông dài thêm 18 mm.
- Mô phỏng: lệnh lọc tăng/giảm tốc 0.35 s, quỹ đạo vung chân êm (cosin, nhấc sin²), bước 50 mm, chu kỳ 0.55 s → đi thẳng 17 cm/s (trước 10), nghiêng ≤ 5°, qua bậc 16 mm không lệch hướng.
- Gọn theo mẫu: đùi = thanh thẳng dạng viên thuốc + hộp servo gối bo tròn; cẳng chân = thanh THẲNG thon dần, lùi ra 3 mm để gập gối không chạm gá hông. Đứng −40°/+40°, nghỉ −11°/−70°. Lab: A/D đi ngang, Q/E quay.
- Khớp đùi và gối thành **càng chữ U** theo mẫu (kẹp servo hai bên, má sau xoay trên vít M3 đồng trục lưng servo; cầu nối ngoài tầm quét hộp servo). Đứng −30°/+30°; quét va chạm: hông −56…+20°, gối −90…+61°, xoay ±45° — giao = 0. Mô phỏng: đi thẳng 17 cm/s, ngang 16 cm/s.
- Càng U đối xứng: cẳng chân mọc từ GIỮA cầu nối chữ U (dưới gối), đùi mọc từ giữa cầu nối khớp hông và ôm hộp servo gối ở giữa — không còn lệch một bên.
- Hộp servo gối dời vào GIỮA càng U hông (YT −3.85 → −12.03): đùi đối xứng ở cả hai khớp. Cẳng chân = cột vuông thon 11→7 mm, đầu bi cao su Ø14 (theo mẫu).
- Cân bằng (lab): PI (tích phân 8/s + tỉ lệ 0.6, lọc 30 ms), bù tới ±35° (trước ±20°). Bàn lắc ±12°: thân nghiêng ≤ 3.8° (trước 6.3°); dốc 20°: ≤ 10.8° (trước 18.8°).
- Gá hông bọc KÍN thân servo đùi tới mặt trục; hộp servo gối dài thêm che hốc tai, bỏ khe dây lộ ra mặt ngoài (dây ra theo mặt mở phía trục). Đùi vòm cong lên 7 mm, cẳng chân cong ra 9 mm rồi thẳng đoạn chạm đất; cầu nối U bo tròn dày 9 mm.
- Lab: cân bằng PI có vùng chết 0.8° + giới hạn tốc độ bù 45°/s (hết giật); giữ hướng theo con quay; bám địa hình (chân duỗi tìm đất quanh lúc đặt chân); độ cao đặt chân theo mặt dốc ước tính. Khu dốc thành dốc liền 10°→20°→mặt bằng→xuống 14°, rộng 1.2 m. Kết quả: đi thẳng 18 cm/s nghiêng ≤ 3.9°; bàn lắc ≤ 4.4°; dốc: lên–xuống hết, nghiêng ≤ 6.2°, lệch hướng 0°; bậc 8/16 mm lên–xuống, lệch 3°.
- Lab: CHẾ ĐỘ LEO (phím V) cho cầu thang — thân nâng (đùi −8°/gối +8°, cao ~93 mm), đi sóng từng chân (3 chân trụ, chu kỳ 1.4 s), dời thân 22 mm ra xa chân sắp nhấc, nhấc 50 mm, phản xạ vấp (+40 mm). Khu 5: cầu thang 4 bậc × 30 mm, sâu 150 mm. Chế độ leo lên hết 4 bậc (nghiêng ≤ 8°); đi thường chỉ lên 2–3 bậc. Giới hạn hiện tại ~30–35 mm/bậc.
- Lab: chế độ leo làm lại theo yêu cầu — VẪN đi chéo như thường, chỉ gầm cao hơn (đùi −28°/gối +28°), nhấc chân +15 mm, bước chậm hơn (chu kỳ 0.6 s). Bỏ đi sóng/dời thân/phản xạ vấp (không ổn định). Cầu thang có thêm chiếu nghỉ 0.5 m + 4 bậc đi xuống (trước có mép hụt 12 cm). Chế độ leo lên–xuống hết (nghiêng ≤ 15°), đi thường kẹt ở bậc trên.
