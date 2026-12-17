# xe-tang-tan-cong · súng v2.0.0 — thiết kế lại: xe trượt + lẫy hãm

**Không lắp lẫn với v1.x.** Người dùng yêu cầu thiết kế lại toàn bộ (2026-12-16). Bản v1.1.x giữ piston qua cả chuỗi bánh răng, trục bánh răng khuyết chỉ đỡ 1 đầu, nên khi chịu lực thì bánh nghiêng, nhảy răng và bắn sớm. Bản này chỉ giữ phần có chức năng.

![](images/01_lap_rap_iso.png)

## Nguyên lý
1. **Kéo:** quay tay quay → bánh răng tay quay 12 răng m1.25 → bánh kép 36/12 → bánh kéo (24 răng + đoạn 6 răng m1.5) → thanh răng dưới **xe trượt** → thanh kéo Ø8 → piston lùi 26 mm. Giảm tốc 6:1.
2. **Giữ:** lùi tới 25.5 mm thì **lẫy hãm** (lò xo đẩy xuống) sập trước mặt xe trượt. Bánh kéo hết răng và nhả ra, nên chỉ có lẫy giữ piston. Bánh răng trượt giữa chừng thì piston chỉ trôi về, **không tự bắn**.
3. **Bắn:** kéo **núm đỏ** lên khoảng 6 mm. Ống đẩy đưa đạn vào nòng, khí nén thổi đạn ra.
4. Mũi ống đẩy lùi qua khỏi băng đạn **dư 5.2 mm** để viên kế tiếp rơi xuống.

![](images/02_mat_cat_hop_so.png)
![](images/03_da_len_dan_lay_giu.png)

## Chi tiết in (ảnh lưới `images/05_tach_roi_luoi.png`, đã xoay sẵn hướng in)
| # | Chi tiết | File | SL | Ghi chú |
|---|---|---|---|---|
| 1 | Khung hộp số | `khung` | 1 | Đế xuống bàn |
| 2 | Thân trước (vách sau → đế nòng) | `than_truoc` | 1 | Đứng trên mặt vách sau |
| 3 | Nắp hộp số | `nap` | 1 | Úp |
| 4 | Tháp lẫy hãm | `thap_ham` | 1 | Đế xuống |
| 5 | Xi lanh | `xi_lanh` | 1 | Đầu xuống, PETG nếu có |
| 6 | Nút xi lanh | `nap_xi_lanh` | 1 | Vành xuống |
| 7 | Piston + ống đẩy + thanh kéo | `piston` | 1 | Thanh kéo xuống, cao 107 |
| 8 | Xe trượt (thanh răng) | `xe_truot` | 1 | Úp, răng lên |
| 9 | Bánh kéo | `banh_keo` | 1 | Mặt bánh 24 răng xuống |
| 10 | Lẫy hãm | `lay_ham` | 1 | |
| 11 | Núm bắn | `num_ban` | 1 | |
| 12 | Đai xi lanh | `dai_xi_lanh` | 1 | Đứng trên mặt đầu |
| 13–15 | Ống đệm trục O / K / T | `ong_o` `ong_k` `ong_t` | 1 mỗi loại | Giữ bánh không xê dịch dọc trục |
| 16 | Bánh kép 12/36 | `banh_rang_kep` | 1 | **Dùng lại v1.1.4** (hoặc v1.1.3 nếu thấy chặt) |
| 17 | Bánh răng tay quay | `banh_rang_tay` | 1 | **Dùng lại v1.1.3** |
| 18 | Tay quay | `tay_quay` | 1 | **Dùng lại v1.1.3** |
| 19 | Núm cầm | `num_cam` | 1 | **Dùng lại v1.1.3** |
| 20–24 | Băng đạn, nắp, đế đẩy, đạn, nòng | | | **Dùng lại v1.1.3** |

## Vật tư mua
| Thứ | SL | Ghi chú |
|---|---|---|
| Lò xo piston Ø13 dây 1.5 | 1 | Đã có; **GIẢ ĐỊNH** ép được từ 48 xuống 22.5 mm |
| Lò xo bút bi (lẫy hãm) | 1 | Ø ngoài ≤ 6, dài ≥ 12 |
| Lò xo bút bi (băng đạn) | 1 | Như v1 |
| O-ring 14 × 2.4 và 6 × 2 | 1 mỗi loại | Như v1 |
| Trục thép Ø3 | 2 × 34.8, 1 × 42, 1 × 11.4 | Trục O, K, T, chốt xe trượt |
| Vít M3 | 8 × 12, 2 × 16, 2 × 10, 1 × 8 | 12: nắp + thân trước; 16: tháp lẫy; 10: đai; 8: núm đỏ |
| Keo 502/epoxy, mỡ silicone | | |

## Lắp ráp
1. Bắt **thân trước** vào đầu 2 vách **khung**: 4 vít M3×12 từ phía trước vách sau.
2. Ép trục thép từ phía vách phải: trục O qua bánh kéo + `ong_o`; trục K qua `ong_k` + bánh kép. Lỗ vách trái kín nên trục không tuột; lỏng thì nhỏ keo.
3. Đặt bánh răng tay quay từ trong khung, cổ Ø7 lòi ra lỗ vách phải. Xỏ `ong_t`, đút trục T từ đầu lục giác vào. Dán tay quay vào đầu lục giác, vặn núm cầm.
4. Xi lanh: O-ring 6×2 vào hốc trước đầu, O-ring 14×2.4 vào piston, bôi mỡ. Lò xo luồn qua thanh kéo, cắm nút xi lanh. Hạ cả cụm vào máng (thanh kéo lọt rãnh vách sau). Bắt đai xi lanh 2 vít M3×10.
5. Đặt xe trượt vào rãnh, đẩy về trước cho thanh kéo vào lỗ, xỏ chốt thép 11.4 từ bên phải.
6. Đậy nắp (4 vít M3×12). Bỏ lò xo quanh cần lẫy hãm, thả lẫy qua lỗ nắp, úp tháp lẫy, bắt 2 vít M3×16 vào 2 vách. Vặn núm đỏ M3×8 lên cần lẫy.
7. Cắm nòng, băng đạn, nạp đạn.

## Sử dụng
- Quay tay quay **theo chiều kim đồng hồ nhìn từ phía tay quay** (suy ra từ mô hình, thử nhẹ tay trước), khoảng 2.9 vòng tới tiếng lẫy sập.
- **Bắn rồi mới quay tiếp.** Quay tiếp khi lẫy đang giữ thì răng đầu sẽ đâm vào thanh răng.

## Thông số
| | |
|---|---|
| Hành trình piston | 25.5 giữ (kéo 26), thể tích nén ~6.5 cm³ (v1 ~5.1) |
| Lực quay tay | khoảng 0.5 kg ở núm (lò xo ~66 N, GIẢ ĐỊNH như v1) |
| Kích thước | khoảng 213 × 71 × 114 mm |
| Nhựa (15 chi tiết mới) | khoảng 106 cm³ thể tích đặc |

## Kiểm tra trước phát hành
| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Không va chạm | Đo giao nhau 378 cặp ở piston 0 và lúc đã lên đạn; phần chuyển động ở 8, 12, 17, 24 mm | 0 |
| Răng ăn khớp suốt hành trình | Quét 0–25.5 mm, lệch thêm 5° thì chạm | Đạt |
| Lẫy giữ, bánh nhả | Quay bánh kéo thêm 10–160° khi lẫy giữ | Không chạm |
| Khe bánh răng | Khoảng tâm +0.2 mỗi cặp; mặt bánh khác trục cách ≥ 0.8 | Đạt |
| In được | 15 file kín, 1 khối; mặt hướng xuống > 45° chỉ là cầu ngắn/đỉnh lỗ | Đạt |
| Bắn thật | In thử | Chưa |

## Giới hạn đã biết
- Chưa in thử. Lò xo piston chưa đo độ ép tối đa.
- Kéo núm đỏ cần khoảng 2 kg (ma sát lẫy dưới tải lò xo).
- Không có chặn quay ngược: quay ngược khi đoạn răng chưa ăn có thể kẹt.
- Bánh kép v1.1.4 (12 răng phóng 1.035) ăn chặt nhất trong bộ.
