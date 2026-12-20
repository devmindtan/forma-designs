# xe-tang-tan-cong · bộ phận **vi-sai-kep** v1.0.2 — hộp vi sai kép quay tay


## Thay đổi v1.0.2 (2026-12-20)
- In thử v1.0.1: lỗ cho thép Ø3 quá chật; bánh hành tinh (vàng) còn cứng.
- Lỗ giữ thép Ø3.0 → **Ø3.3** (đẩy tay; lỏng thì nhỏ keo, nhất là 3 chốt hành tinh trong cần). Lỗ quay trên thép → **Ø3.5**.
- Bánh hành tinh thu nhỏ 3%, răng trong vành phóng 3.2% (trước 2.2%). Bánh trời giữ như v1.0.1.
- **In lại:** hành tinh ×6, cần, cần trong, s1, s2, tay quay lái, tay cầm, vách phải, vách trái, vành răng ×2. Bánh trời, đế, các bánh khác dùng lại.

## Thay đổi v1.0.1 (2026-12-18)
- In thử v1.0.0: bánh trời ăn bánh hành tinh rất chật (cặp trời–hành chưa có khe, quỹ đạo R15 đúng khoảng tâm lý thuyết).
- Bánh trời thu nhỏ 4% (~0.3 mm ở vòng chia), lắc tự do ±1.4°. **Chỉ in lại 2 bánh trời** (`xe_tang_vi_sai_mat_troi`); còn lại giống v1.0.0.
Phát hành 2026-12-16. **Bản thử quay tay** (chưa gắn motor) để kiểm nguyên lý lái của xe tăng tấn công trước khi làm thân xe.
Phiên bản bộ phận này **độc lập** với súng (`releases/v1.x`) và các bộ phận khác.

![](images/01_lap_rap_iso.png)

## Nguyên lý
Mỗi bên 1 bộ bánh răng hành tinh: **mặt trời** 12 răng · **hành tinh** 12 × 3 · **vành** 36 răng trong + 44 răng ngoài (module 1.25).
- **Tay quay ĐỎ (chạy):** quay 2 mặt trời (chung trục lục giác) → 2 bánh sao quay **cùng chiều, cùng tốc** (chạy thẳng).
- **Tay quay XANH (lái):** quay 2 vành **ngược nhau** qua S1/S2 → 2 bánh sao **ngược nhau** (xoay tại chỗ).
- Quay cả hai: một bên nhanh, một bên chậm (rẽ). Kiểu hộp số lái vi sai của xe tăng thật (Merritt-Brown).
- Tỉ số tay đỏ → bánh sao: 28/44 × 12/48 = 0.159 (quay tay ~6.3 vòng → bánh sao 1 vòng).

![](images/05_mo_vach_trai.png)

## Chi tiết in (số khớp `images/03_tach_roi.png`)
| # | File (`print/stl`, `print/3mf`) | SL | Ghi chú |
|---|---|---|---|
| 1 | `xe_tang_vi_sai_vanh_rang` | 2 | |
| 2 | `xe_tang_vi_sai_mat_troi` | 2 | lỗ lục giác 8.4 |
| 3 | `xe_tang_vi_sai_hanh_tinh` | 6 | lỗ Ø3.4 |
| 4 | `xe_tang_vi_sai_can` | 2 | cần + trục ra bánh sao |
| 5 | `xe_tang_vi_sai_can_trong` | 2 | |
| 6 | `xe_tang_vi_sai_truc_luc_giac` | 1 | |
| 7 | `xe_tang_vi_sai_banh_vao` | 1 | 44 răng |
| 8 | `xe_tang_vi_sai_s1` | 1 | |
| 9 | `xe_tang_vi_sai_s2` | 1 | |
| 10 | `xe_tang_vi_sai_truc_day` | 1 | 28 răng + đầu lục giác |
| 11 | `xe_tang_vi_sai_tay_quay_day` | 1 | đỏ |
| 12 | `xe_tang_vi_sai_tay_quay_lai` | 1 | xanh |
| 13 | `xe_tang_vi_sai_tay_cam` | 2 | |
| 14 | `xe_tang_vi_sai_banh_lai` | 1 | 12 răng |
| 15 | `xe_tang_vi_sai_vach_trai` | 1 | |
| 16 | `xe_tang_vi_sai_vach_phai` | 1 | |
| 17 | `xe_tang_vi_sai_de_hop` | 1 | |
| — | `xe_tang_vi_sai_banh_sao_trinh_sat`, `..._nap_sao_trinh_sat` | 2 + 2 | lấy nguyên từ xe-tang-trinh-sat v2.1.0 |

**In:** PLA/PETG, **lớp 0.12–0.16** (răng module 1.25), tường 3, infill 40 %. File đã xoay sẵn hướng in, không cần support (răng bánh 16 trên S1/S2 nhô ~1.8 mm — cầu ngắn, in được).
Vách: mặt ngoài úp bàn, gờ vòng bi ngửa lên. Đế: nằm phẳng.

![](images/04_huong_in.png)

## Vật tư mua
| Vật tư | SL | Dùng cho |
|---|---|---|
| Vòng bi **608ZZ** 8 × 22 × 7 | 2 | trục cần ra bánh sao (2 vách) |
| Vòng bi **623ZZ** 3 × 10 × 4 | 7 | S1, S2, trục lái (2 vách) + trục đẩy (vách phải) |
| Vòng bi **695ZZ** 5 × 13 × 4 | 1 | trục đẩy (vách trái) |
| Thép Ø3 | 58 × 2, 67 × 1, 66 × 1, 13.5 × 6 | S1, S2 · trục đẩy · trục lái · chốt hành tinh |
| Vít M3 × 12 | 4 | 2 vách vào đế |
| Vít M3 × 20 | 2 | tay cầm |
| Vít M3 × 8 | 2 | bánh sao vào cần |
| Mỡ bò / silicone | | bánh răng, chốt hành tinh |

## Lắp ráp
1. Ép vòng bi vào vách: 608 + 623 (+ 695 ở vách trái). Lỏng → 1 giọt 502.
2. Ép 3 chốt thép 13.5 vào `can`, lồng 3 hành tinh, ép `can_trong` lên đầu chốt. Làm 2 bộ.
3. Lồng `mat_troi` + `vanh_rang` vào mỗi bộ; xỏ `truc_luc_giac` qua `mat_troi` – `banh_vao` – `mat_troi`.
4. Bắt `vach_phai` vào `de_hop` (2 × M3 × 12). Cắm trục cần phải vào 608 của vách phải.
5. Xỏ thép 58 qua vòng bi vách phải → `s2` (ép chặt, gờ dưới về phía vách phải); thép 58 → `s1`; thép 67 → `truc_day`; thép 66 → `banh_lai`.
6. Úp `vach_trai` (trục cần trái, các trục thép vào vòng bi), bắt 2 × M3 × 12 vào đế.
7. Lắp `tay_quay_day` vào đầu lục giác trục đẩy; ép `tay_quay_lai` lên thép trục lái (thêm 502). Bắt `tay_cam` bằng M3 × 20 (vặn tới khi tay cầm còn xoay).
8. Cắm bánh sao vào 2 đầu trục cần, vít M3 × 8, đậy nắp sao.

## Thông số / kiểm tra
| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Va chạm | 51 khối (cả vòng bi, thép, bánh sao), 1275 cặp | 0 (trừ mối ép thép có chủ đích) |
| Biên sai số in | bản siết thêm 0.25 mm mọi ăn khớp | không cặp nào kẹt |
| Tay quay | 12 góc × 2 tay quay + tay cầm vs bánh sao, vách, mặt bàn | 0; tay xanh cách bàn 5.5 |
| In được | 17 chi tiết kín, 1 khối, hướng in không support | Đạt |
| Kích thước | | 122 × 99 × 143 (cả bánh sao) |

Dung sai: khe ăn khớp +0.4 vào khoảng cách tâm, vành trong nới 2.2 %, hốc vòng bi Ø+0.15, khe dọc trục ≥ 0.4.

## Giới hạn đã biết
- Chưa in thử: độ trơn phụ thuộc máy in. In thử trước 1 hành tinh + 1 vành + 1 vách để kiểm khe.
- Bánh hành tinh không vòng bi (không có loại phổ thông đủ nhỏ) — cần mỡ.
- Tay quay lái ép trên trục thép tròn: mômen lớn có thể trượt → dán 502.
- Bản gắn motor (JGA25 + N20) có trong nguồn: `MOTOR=1 python3 gen_vi_sai.py` (chưa phát hành).

## Nguồn
`source/gen_vi_sai.py` → `source/vi_sai_kep.forma`; cảnh lắp `source/lap_rap.forma`.
