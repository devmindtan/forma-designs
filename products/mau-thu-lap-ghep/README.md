# mau-thu-lap-ghep — mẫu in thử độ vừa

- **Trạng thái:** mẫu thử rời, **không có phiên bản**, không thuộc sản phẩm nào. In trước để chọn khe hở rồi mới in sản phẩm thật, đỡ tốn nhựa.
- **Nguồn:** `python3 src/mau_thu.py` → `src/mau_thu.forma` (cảnh tổng, xem trên web) + `work/in/forma/` từng mẫu; file in `work/in/stl`, `work/in/3mf`. Ảnh: `work/mau_thu.png`.

## Mẫu chung
| Mẫu | Thử gì |
|---|---|
| `mau_hoc_servo` | 4 vòng ôm thân SG90, khe/phía 0.2 · 0.3 · 0.4 · 0.5 (số 2–5 = khe × 10) |
| `mau_then_hoa` | 5 moay-ơ then hoa 21 răng cho trục SG90, module 0.219 → 0.239 (số 1–5, chặt → lỏng) |
| `mau_lo_vit` | Lỗ mồi M2.5 Ø1.9/2.0/2.1/2.2 (hàng trên) · lỗ thông M3 Ø3.2/3.4/3.6 (hàng dưới) |

## Khớp thật (cắt từ hình học robot-nhen hiện tại)
| Mẫu | Thử gì |
|---|---|
| `khop_hong` | Hốc servo + lỗ vít tai + lỗ M3 quay |
| `khop_goi` + `ma_dui` | Hốc servo gối, cầu nối + má trước có then hoa, vít M2.5 × 12 |
| `khop_cang` + `ma_cang` | Đầu cẳng (má sau + cầu nối) + má trước; in đứng, support ở cầu nối |

Ghi lại số vừa nhất (vd "hốc 3, then hoa 4, lỗ mồi 2.0") để dùng cho sản phẩm sau.
