# Yoyo looping — v1.1.1 (2026-12-14)

Yoyo 2 nửa giống hệt, vòng bi R188, vít M4 tháo được, đệm phản hồi O-ring (giật là lên). Hai biến thể dùng **chung linh kiện mua**.

| Biến thể | Kích thước | Khối lượng 1 nửa (đặc, PLA) | Thư mục |
|---|---|---|---|
| `nho` | Ø46 × 31.36 | ~22 g (in thật ít hơn theo infill) | `nho/` |
| `lon` | **Ø60** × 31.36 | ~37 g | `lon/` |

Bản lớn giống hệt bản nhỏ trong vùng r ≤ 11 mm (vòng bi, vít, rãnh O-ring, khe dây); chỉ giãn vành.

**Thay đổi so với v1.0.0:** bỏ khoét mặt ngoài (in không cần support, mặt ngoài phẳng, không sần); bản lớn Ø56 → Ø60 (không lắp lẫn nửa v1.0.0 bản lớn). Linh kiện mua không đổi.

## Chi tiết (số khớp ảnh `images/04_tach_roi.png`)

| # | Chi tiết | SL | Nguồn |
|---|---|---|---|
| 1, 2 | Nửa yoyo (`*_nua`) | 2 | in |
| 3 | Vòng bi R188 (6.35 × 12.7 × 4.762) | 1 | mua |
| 4, 5 | O-ring 20 × 2.4 (OD × dây) | 2 | mua |
| 6 | Vít M4×25 đầu tròn chữ thập (ISO 7045; M4×30 cắt bớt 5 mm)| 1 | mua |
| 7 | Đai ốc M4 (ISO 4032) | 1 | mua |
| — | Dây yoyo cotton/polyester | 1 | mua |

## In
- `print/stl|3mf/*_nua` — in **2 cái**. Úp mặt ngoài xuống bàn, không support.
- Lớp 0.2, 4–5 viền, infill 15–20 %. Hai nửa nên in cùng thông số để cân.

## Lắp
1. Ấn đai ốc vào hốc lục giác một nửa (A); nửa kia (B) giữ đầu vít.
2. Đặt O-ring vào rãnh mặt trong mỗi nửa (ôm vách trong).
3. Lồng vòng bi vào trụ định tâm nửa A, úp nửa B, xiết vít vừa chặt (kẹp vòng trong).
4. Luồn dây quanh vòng bi.

## Thông số kỹ thuật
- Khe dây 4.76 tại vòng bi; khe giữa 2 O-ring ~4.0 → dây cọ đệm khi quay chậm → giật lên.
- Kiểm tra va chạm: 2 nửa / O-ring / vít / dây = 0.

## Tinh chỉnh
| Hiện tượng | Sửa |
|---|---|
| Giật không lên | dán 1 lớp băng keo dưới đáy rãnh O-ring (nhô thêm ~0.2) |
| Lên quá sớm, không ngủ (sleep) | O-ring dây mảnh hơn, hoặc mài nhẹ |
| Vòng bi lắc | trụ định tâm in to quá/nhỏ quá → chỉnh XY compensation |

## Giới hạn đã biết
- Chưa in thử. Rãnh O-ring chưa xác minh với O-ring thật.

## Thay đổi so với v1.1.0
- Vít đầu tròn chữ thập: nửa B có hốc tròn Ø8.7 sâu 5 (đầu vít chìm 1.9), nửa A giữ hốc lục giác đai ốc → **in 2 file khác nhau** `nua_a`, `nua_b` (1 cái mỗi loại).
- Tua vít chữ thập PH2 để vặn. Ảnh 01/03/04 giữ từ v1.1.0 (khác hốc đầu vít).
