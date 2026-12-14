# yoyo-looping — Yoyo looping in 3D

Yoyo looping Ø46, 2 nửa giống nhau, **tháo ra được** bằng vít M4 + vòng bi **R188** (Size C chuẩn, 6.35 × 12.7 × 4.762). Lắp theo hướng dẫn
"Parametric Looping Yoyo Assembly guide" (chốt ép → vòng bi → dây → nửa còn lại; có thể dán keo).

**Phiên bản hiện hành:** v1.1.1 (2026-12-14) — nho Ø46 / lon Ø60, vít M4×25 đầu tròn chữ thập
**Trạng thái:** chờ duyệt

| Thông số | |
|---|---|
| Kích thước | Ø46 × 31.4 |
| Lắp | vít M4×25 đầu trụ + 1 đai ốc M4 trong hốc lục giác mặt ngoài — vặn ra để thay dây/vòng bi |
| Định tâm vòng bi | trụ Ø6.30 cao 2.0 mỗi nửa cắm vào lỗ Ø6.35 |
| Gờ đệm | r 3.15–4.0, cao 0.3 — chỉ kẹp vòng trong |
| Gap | 4.76 tại vòng bi, mặt phẳng 5.36 rồi loe cong ra vành |
| Rãnh mặt trong | r 7.5–10.5 sâu 1.0 — trang trí (không cần đệm) |
| Mặt ngoài | khoét vành khuyên r 6.5–18 sâu 1.0 (thành 45°) — dồn khối lượng ra vành |
| In | 2 nửa giống nhau, úp mặt ngoài xuống, không support; 4–5 viền, infill 15–20% (dồn khối lượng ra vành) |
| Vật tư | xem bảng bộ phận |


## Biến thể

| Biến thể | Nguồn | Kích thước | Ghi chú |
|---|---|---|---|
| `nho` | `src/nho/yoyo.forma` | Ø46 × 31.36 | bản gốc |
| `lon` | `src/lon/yoyo_lon.forma` | Ø60 × 31.36 | cùng vòng bi R188, vít M4×25, O-ring 20×2.4; chỉ giãn phần vành |

## Bộ phận

| # | Bộ phận | SL | Nguồn | Ghi chú |
|---|---|---|---|---|
| 1 | Nửa thân (`yoyo_nua.stl`) | 2 | in | giống hệt nhau |
| 2 | Vòng bi R188 (Size C chuẩn) 6.35×12.7×4.762 | 1 | mua | |
| 3 | Vít M4×25 đầu trụ lục giác chìm (ISO 4762) | 1 | mua | lục giác 3 mm để vặn |
| 4 | Đai ốc M4 (ISO 4032) | 1 | mua | ép vào hốc nửa A |
| 5 | Dây yoyo polyester | 1 | mua | |
