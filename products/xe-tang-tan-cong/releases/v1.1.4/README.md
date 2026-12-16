# xe-tang-tan-cong · súng v1.1.4 — module súng xoay tay

Sửa so với v1.1.1 (in lại **piston (7)**, **nút xi lanh (6)**, in thêm **ống đẩy (21)**; còn lại dùng chung v1.1.1):
- **Piston trơn hơn:** vành đầu Ø17.0 (hở 0.5/bên, không cạ thành), váy có răng Ø16.6 (hở 0.7/bên), răng thanh răng rộng 5.2 (hở 0.6/bên trong rãnh 6.4). Lòng váy Ø14.6 giữ nguyên. Rãnh O-ring giữ nguyên → O-ring vẫn ép 18 %, kín.
- **Ống đẩy in rời (21)**, trụ đặc Ø6: chốt Ø4 cắm vào lỗ trên mặt piston rồi **dán** (502/epoxy, giữ thẳng trục khi keo khô). Không còn lỗ tròn: hơi nén đi qua **2 rãnh dọc** trên/dưới ống ra nòng. In nằm ngang, nên dùng brim.
- **Đĩa đế lò xo** trên nút xi lanh dày 2.5 (trước 1.5), mặt tựa lò xo giữ nguyên chỗ cũ.

![](images/11_ong_day_roi.png)
![](images/12_mat_cat_piston.png)


## Thay đổi v1.1.4 (so với v1.1.3)
- Bánh 12 răng m1.5 của **banh_rang_kep** phóng theo hướng kính 1.035: đỉnh răng từ R10.5 lên R10.87, ăn sâu hơn khoảng 0.37 mm với bánh 18 răng của bánh răng khuyết (br). Khoảng tâm vẫn 23.
- Lý do: khi chịu lực, br (trục chỉ đỡ một bên) bị đẩy xuống, răng lỏng rồi trượt.
- **Chỉ in lại banh_rang_kep.** Các chi tiết khác giống v1.1.3.
- Giới hạn: chưa chặn được việc br bị nghiêng. Gối chặn hoặc đỡ trục hai bên sẽ làm ở bản sau.
- Kiểm: giao nhau bánh kép với br = 0, với bánh tay quay = 0; chi tiết kín, 1 khối. Răng phóng to lệch bước khoảng 0.16 mm, cần in thử.

## Thay đổi của v1.1.4 so với v1.1.2 — trục A (bánh răng khuyết) không còn lỏng
- **In lại:** `than_sung`, `banh_rang` (khuyết). **In thêm:** `ong_lot` (ống lót Ø5 / lỗ 3.4, dài 24.4, in đứng).
- Thân: **hốc lục giác** (giữa mặt 5.8, sâu 2.6) ở mặt −y quanh trục A → **êcu M3 nằm chìm**, không xoay.
- Bánh răng khuyết: lỗ Ø3.3 → **Ø5.4** (quay trên ống lót) + **hốc Ø6.2 sâu 3.3** ở mặt bánh 18 răng cho đầu vít.
- Vít **M3 × 35 đầu trụ** xỏ từ phía hộp số → bánh răng → ống lót → thân → êcu. Siết chặt: ống lót bị kẹp cứng vào thân, trục không bị đẩy ra; bánh răng quay trên ống lót.
- Không lắp lẫn với v1.1.2 (bánh răng khuyết + thân phải in cùng bản).

![](images/13_truc_a_ong_lot.png)

## Thay đổi của v1.1.1 so với v1.1.0

Sửa so với v1.1.0 (in lại **vỏ hộp số (4)**, **cần cóc (18)**, in thêm **trụ lò xo (19)**, **vấu nắp (20)**, in lại **nắp thân (2)**; còn lại dùng chung v1.1.0):
- **Trụ tựa lò xo cóc in rời (19)**, **chân dán giữ nguyên vuông 4.4 × 5.8** (diện tích dán tối đa), chỉ vát 1.2 quanh đầu ngoài. Chốt Ø2.4 cắm vào lỗ Ø2.8 trên mặt vỏ hộp số để canh vị trí, rồi **dán** (keo 502/epoxy). Vỏ hộp số in phẳng hơn, không còn khối nhô.
- **Vấu nắp thân in rời (20)**, dán vào hốc 4.2 × 6.8 sâu 1.5 ở đầu nắp → nắp in phẳng, không còn vấu treo.
- Cần cóc có núm Ø2.4 dài 2.5 xỏ vào lò xo; trụ có lỗ Ø4.6 giữ đầu kia (hình: trụ lò xo, trái nhìn phía chân dán + chốt, phải nhìn phía đầu vát) → lò xo không tuột.

![](images/09_lo_xo_coc.png)

Các thay đổi của v1.1.0 so với v1.0.1 (**không lắp lẫn**: in lại thân, nắp thân, xi lanh, nút xi lanh, piston):
- **Hết xì hơi:** khe thanh răng ở đáy xi lanh giờ luôn nằm **sau** giooăng piston (v1.0.x khí thoát qua khe suốt 16 mm đầu hành trình).
- **Luồn được piston:** khe hở ra tới đuôi xi lanh; xi lanh, piston, nòng, băng đạn dời lên trước 20 mm, thân dài thêm 20.
- **Lắp không vướng:** thả cụm xi lanh từ trên xuống (khe 6.8 trên vách cho ống đẩy, vấu nắp bịt lại), luồn bánh răng khuyết sau cùng.
- **O-ring đầu xi lanh** nằm trong hốc mở ở mặt trước, thả vào là xong.
- **Thanh răng bám suốt 26 mm** vào váy piston (váy dài 45); đế lò xo thành trụ + đĩa thò vào trong váy.

Súng khí nén bắn từng viên cho tháp pháo xe tăng: **xoay tay quay để lên đạn, ấn cần đỏ để bắn**. Không cần điện, servo hay firmware.

![](images/01_lap_rap_iso.png)

## Nguyên lý
1. **Lên đạn:** xoay tay quay khoảng 1.4 vòng. Hộp số 4.5:1 quay bánh răng khuyết, kéo thanh răng dưới piston lùi lại 17 mm và nén lò xo.
   - Bánh cóc 18 răng trên trục tay quay kêu "tách" sau mỗi 20°, buông tay lúc nào cũng được.
   - Khi mũi ống đẩy rút khỏi băng đạn, viên đạn kế tiếp rơi xuống môi giữ.
2. **Bắn:** ấn đầu tròn của cần đỏ **về phía sau** khoảng 3 mm. Cóc nhả, lò xo đẩy piston lao tới.
   - Mũi ống đẩy đưa viên đạn vào nòng và bịt kín phía sau.
   - Khí nén trong xi lanh đi qua lòng ống đẩy, thổi viên đạn bay ra.
   - Lực đẩy đạn chủ yếu là khí nén, không phải cú đập.
3. Khi bắn, tay quay **quay ngược khoảng 1.4 vòng**. Giữ ngón tay xa tay quay.
4. **Không xoay quá khoảng 1.6 vòng:** bánh răng khuyết hết răng thì súng tự bắn.

![](images/06_mat_cat.png)

## Chi tiết in

![](images/07_tach_roi.png)

| # | Chi tiết | File | SL | Hướng in | Vật liệu |
|---|---|---|---|---|---|
| 1 | Thân súng | `than_sung` | 1 | đáy xuống bàn | PETG/PLA |
| 2 | Nắp thân | `nap_sung` | 1 | úp, mặt trên xuống | PLA |
| 3 | Tấm lưng hộp số (dày 0.95) | `tam_lung` | 1 | nằm phẳng | PLA |
| 4 | Vỏ hộp số | `hop_so` | 1 | vách ngoài xuống bàn | PLA |
| 5 | Xi lanh | `xi_lanh` | 1 | đứng, đầu xi lanh xuống | PETG (kín khí) |
| 6 | Nút xi lanh + trụ + đĩa đế lò xo dày 2.5 | `nap_xi_lanh` | 1 | gờ xuống, trụ lên | PETG |
| 7 | Piston + thanh răng (lỗ dán ống đẩy) | `piston` | 1 | đứng, mặt piston lên | **PETG** |
| 8 | Nòng | `nong` | 1 | đứng, đầu cắm xuống | PLA |
| 9 | Băng đạn | `bang_dan` | 1 | đứng | PLA |
| 10 | Nắp băng đạn | `nap_bang` | 1 | úp | PLA |
| 11 | Đế đẩy đạn | `de_dan` | 1 | núm lên | PLA |
| 12 | Viên đạn | `dan` | 10+ | đáy xuống bàn | PLA |
| 13 | Bánh răng khuyết + 18 răng | `banh_rang` | 1 | bánh 18 răng xuống, **cần support** dưới bánh khuyết | **PETG** |
| 14 | Bánh răng kép 12/36 | `banh_rang_kep` | 1 | bánh 36 răng xuống | PETG/PLA |
| 15 | Bánh răng tay quay (đầu lục giác) | `banh_rang_tay` | 1 | bánh răng xuống | PETG/PLA |
| 16 | Tay quay + bánh cóc | `tay_quay` | 1 | bánh cóc xuống, **cần support** dưới cánh tay quay | PETG/PLA |
| 17 | Núm cầm (quay tự do) | `num_cam` | 1 | úp, hốc đầu ốc xuống bàn | PLA |
| 18 | Cóc giữ / cần bắn | `coc_giu` | 1 | mặt ngoài xuống bàn | PETG |
| 19 | Trụ lò xo cóc (dán) | `tru_lo_xo` | 1 | mặt có lỗ lò xo xuống, chốt lên | PLA |
| 20 | Vấu nắp thân (dán) | `vau_nap` | 1 | nằm nghiêng (mặt 6.6 xuống bàn) | PLA |
| 21 | Ống đẩy (dán vào piston) | `ong_day` | 1 | nằm ngang, brim | **PETG** |

Thông số in: lớp 0.2, 4 đường viền, độ đặc 40% cho bánh răng và piston, 20% cho phần còn lại.

File in nằm trong `print/stl/` và `print/3mf/`, đã xoay sẵn theo hướng in. STEP từng chi tiết và bản lắp ráp nằm trong `cad/`.

## Vật tư mua
| Vật tư | SL | Dùng cho |
|---|---|---|
| Lò xo nén Ø13, dây 1.5 (sẵn có) | 1 | piston |
| O-ring 14 × 2.4 | 1 | piston |
| O-ring 6 × 2 | 1 | đầu xi lanh (ống đẩy) |
| Lò xo bút bi Ø4–6 | 2 | 1 cho băng đạn, 1 cắt dài ~9 mm cho cóc |
| Vít M3 × 8 | 4 | nắp thân |
| Vít M3 × 20 | 3 | vỏ hộp số + trục bánh răng kép |
| Vít M3 × 30 | 2 | trục tay quay, trục cóc |
| Vít M3 × 35 đầu trụ + êcu M3 | 1 + 1 | trục bánh răng khuyết (trục A), êcu chìm mặt −y thân |
| Vít M3 × 16 | 1 | trục núm cầm |

## Lắp ráp
Đặt thân nằm nghiêng, mặt +y (mặt có lỗ trục) hướng lên.
1. **Cụm xi lanh (làm ngoài thân):**
   - Thả O-ring 6×2 vào hốc ở mặt trước đầu xi lanh. Lắp O-ring 14×2.4 vào rãnh piston. Bôi chút mỡ silicone.
   - Luồn piston từ **đuôi** xi lanh vào, ống đẩy đi trước, thanh răng trượt theo khe đáy (hở ra đuôi).
   - Bỏ lò xo vào váy piston, cắm nút xi lanh: trụ + đĩa đế thò vào trong lò xo, rãnh trên nút quay xuống trùng khe.
   - Thả cả cụm vào thân **từ trên xuống**, piston ở vị trí tới. Ống đẩy lọt qua khe 6.8 trên vách trước.
2. **Nòng:** ép vào hốc đầu thân.
3. **Bánh răng khuyết (13):** **lắp sau cụm xi lanh.** Luồn theo trục từ mặt +y qua lỗ Ø22 của thân, piston ở vị trí tới: răng bánh khuyết trượt vào giữa răng thanh răng. Nhét êcu M3 vào hốc lục giác mặt −y thân; lồng ống lót vào bánh răng, xỏ vít M3×35 từ phía +y (đầu vít vào hốc trên mặt bánh 18 răng) qua ống lót, thân, siết chặt vào êcu.
4. **Tấm lưng (3):** đặt vào mặt +y của thân, khớp các lỗ.
5. **Bánh răng tay quay (15):** đặt lên trụ ren trên mặt thân.
6. **Bánh răng kép (14):** đặt bánh 12 răng ăn với bánh 18 răng, bánh 36 răng ăn với bánh tay quay.
7. **Vỏ hộp số (4):** úp lên, đầu lục giác của bánh tay quay ló ra ô mở. Bắt vít:
   - 2 vít M3×20 ở 2 góc dưới;
   - 1 vít M3×20 ở trục bánh răng kép;
   - góc trên (x 26) để trống, dành cho bước 9.
8. **Tay quay (16):** cắm vào đầu lục giác, vặn vít M3×30 vào giữa. Chỉ vặn tới khi tay quay còn quay trơn.
   - **Núm cầm (17):** xỏ vít M3×16 từ đỉnh núm (đầu ốc chìm trong hốc), vặn vào trụ ren ở đầu cánh tay quay. Vặn tới khi núm còn xoay tự do (khe 0.2).
9. **Cóc giữ (18):** đặt lên góc trên vỏ hộp số, vặn vít M3×30 xuyên qua cóc và vỏ vào thân. Nhét lò xo cóc giữa trụ trên vỏ và cần đỏ.
10. **Băng đạn:** cắm vào giếng trên thân, nạp đạn, rồi đặt đế đẩy, lò xo và nắp băng đạn.
10b. **Trụ lò xo (19):** cắm chốt vào lỗ Ø2.8 trên mặt vỏ hộp số (lỗ lò xo quay về phía cần đỏ), nhỏ keo, giữ 1 phút. Sau đó mới đặt lò xo và lắp cần.
11. **Nắp thân:** dán vấu (20) vào hốc ở đầu nắp (mặt phẳng ngang mặt nắp, phần vấu thò ra khỏi đầu nắp). Đậy nắp: vấu lọt vào khe trên vách trước. 4 vít M3×8.

![](images/08_thu_tu_lap.png)

**Thử:** xoay tay quay phải nghe tiếng tách. Ấn cần thì piston phải lao tới.

## Thông số
| Thông số | Giá trị |
|---|---|
| Kích thước lắp ráp | khoảng 173 × 73 × 97 mm (dài × rộng × cao, tính cả băng đạn) |
| Đạn | Ø7.5 × 13, váy đuôi kín khí, lỗ đuôi Ø4 |
| Nòng | dài 60, lòng Ø7.7 |
| Hành trình piston | 17 mm (giữ ở 110° bánh răng khuyết), thể tích quét khoảng 4 cm³ |
| Tỉ số hộp số | 4.5 : 1 |
| Lực xoay tay | khoảng 1 kg ở chốt cầm (lò xo k ≈ 3.3 N/mm) |
| Băng đạn | 5 viên |

## Chỉ tiêu nghiệm thu
| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Không chi tiết nào chồng lên nhau ở trạng thái đã lên đạn | `intersect` từng cặp | Đạt: chỉ có vít ăn vào lỗ ren |
| Mỗi chi tiết in liền khối và kín | `eval`: kín, 1 khối | Đạt (18/18) |
| Cóc chặn quay ngược | Quay bánh cóc ngược 3° rồi `intersect` với cóc | Đạt (bị chặn) |
| Ấn cần thì cóc nhả | Nghiêng cóc 9° rồi `intersect` với bánh cóc | Đạt (không chạm) |
| Lắp được theo thứ tự | Rà từng bước lắp | Đạt: vỏ hộp số hở mặt sau + tấm lưng rời, tay quay rời |
| Buồng nén kín | Dò vách xi lanh trước giooăng (x −5 / −7) | Đạt: khe chỉ tới −5.6, giooăng lùi hết ở −4.5 |
| Luồn piston, piston chạy hết hành trình | Giao piston với xi lanh, nút, thân ở vị trí tới / giữa / lùi hết | Đạt (= 0) |
| Thả cụm xi lanh từ trên xuống | Giao cụm với thân ở 1 → 25 mm | Đạt (= 0) |
| Luồn bánh răng khuyết theo trục | Giao khi trượt 20 → 0 mm | Đạt (= 0) |
| Ống đẩy không kẹt đuôi đạn | Lỗ đuôi Ø4 < mũi ống đẩy Ø6 | Đạt |

## Giới hạn đã biết
- Chưa in thử. Độ khít O-ring, lực lò xo và tầm bắn chưa đo.
- **Lò xo piston GIẢ ĐỊNH dài 48 khi thả lỏng** (Ø13, dây 1.5). Lò xo khác chiều dài: chỉnh vị trí đĩa đế trên nút xi lanh. Lò xo dài ~60 + lùi đĩa đế 12 → bắn mạnh ~2.2×, tay quay nặng ~1.6×.
- Tay quay quay ngược khi bắn, giữ tay xa.
- Xoay quá khoảng 1.6 vòng thì súng tự bắn.
- Bánh răng khuyết và tay quay cần support khi in.
- Trục bánh răng khuyết vẫn chỉ đỡ một đầu (bánh 36 răng trục B quét qua đầu trục A), nhưng ống lót được kẹp cứng vào thân bằng vít + êcu. Mũi vít lòi ~0.6 ngoài êcu.

## Bảng tinh chỉnh sau in thử
| Triệu chứng | Chỉnh |
|---|---|
| Xi lanh xì hơi | Rãnh O-ring nông hơn 0.1, hoặc in xi lanh PETG 100% |
| Cóc trượt răng | Dùng lò xo cóc cứng hơn |
| Tay quay nặng | Bôi mỡ bánh răng, kiểm vít trục có siết quá không |
| Đạn kẹt nòng | Váy đuôi đạn Ø7.5 → 7.4 |
