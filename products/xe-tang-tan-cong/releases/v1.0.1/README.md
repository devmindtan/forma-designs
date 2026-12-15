# xe-tang-tan-cong v1.0.1 — module súng xoay tay

Sửa so với v1.0.0: tay quay thon liền mạch, **núm cầm rời quay tự do trên ốc M3×16** (chi tiết 17). Lắp lẫn với v1.0.0: chỉ cần in lại 2 chi tiết 16, 17.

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
| 6 | Nắp xi lanh | `nap_xi_lanh` | 1 | gờ xuống | PLA |
| 7 | Piston + thanh răng + ống đẩy | `piston` | 1 | đứng, ống đẩy lên | **PETG** |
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
| Vít M3 × 40 | 1 | trục bánh răng khuyết (trục A) |
| Vít M3 × 16 | 1 | trục núm cầm |

## Lắp ráp
Đặt thân nằm nghiêng, mặt +y (mặt có lỗ trục) hướng lên.
1. **Xi lanh và piston:**
   - Lắp O-ring 6×2 vào rãnh đầu xi lanh, O-ring 14×2.4 vào rãnh piston. Bôi chút mỡ silicone.
   - Luồn ống đẩy qua đầu xi lanh, cho lò xo vào váy piston, rồi đóng nắp xi lanh.
   - Đặt cụm này vào thân từ phía trên, thanh răng quay xuống khe đáy.
2. **Nòng:** ép vào hốc đầu thân.
3. **Bánh răng khuyết (13):** luồn từ mặt +y qua lỗ Ø22 của thân cho bánh khuyết ăn vào thanh răng. Xỏ vít M3×40 từ mặt −y vào làm trục.
   - Phải đẩy piston về hết phía trước và xoay bánh răng sao cho phần **không răng** quay lên thanh răng thì mới đặt vào được.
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
11. **Nắp thân:** 4 vít M3×8.

**Thử:** xoay tay quay phải nghe tiếng tách. Ấn cần thì piston phải lao tới.

## Thông số
| Thông số | Giá trị |
|---|---|
| Kích thước lắp ráp | khoảng 153 × 73 × 97 mm (dài × rộng × cao, tính cả băng đạn) |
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
| Ống đẩy không kẹt đuôi đạn | Lỗ đuôi Ø4 < mũi ống đẩy Ø6 | Đạt |

## Giới hạn đã biết
- Chưa in thử. Độ khít O-ring, lực lò xo và tầm bắn chưa đo.
- Tay quay quay ngược khi bắn, giữ tay xa.
- Xoay quá khoảng 1.6 vòng thì súng tự bắn.
- Bánh răng khuyết và tay quay cần support khi in.
- Trục bánh răng khuyết chỉ được đỡ một đầu (vít M3×40 bắt từ mặt −y).

## Bảng tinh chỉnh sau in thử
| Triệu chứng | Chỉnh |
|---|---|
| Xi lanh xì hơi | Rãnh O-ring nông hơn 0.1, hoặc in xi lanh PETG 100% |
| Cóc trượt răng | Dùng lò xo cóc cứng hơn |
| Tay quay nặng | Bôi mỡ bánh răng, kiểm vít trục có siết quá không |
| Đạn kẹt nòng | Váy đuôi đạn Ø7.5 → 7.4 |
