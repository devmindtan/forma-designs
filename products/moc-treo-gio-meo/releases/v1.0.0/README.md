# Móc treo giỏ hình mèo — v1.0.0 (2026-12-09)

Móc treo giỏ bắt vít tường, mặt hình đầu mèo (mắt, mũi, má, lòng tai nổi), móc chữ J dẹt có bo lõm gốc. Phần nhựa thiết kế theo tính toán lực cho 5 kg × SF3; khâu yếu là vít/tắc kê.

## Thư mục

| Thư mục | Nội dung |
|---|---|
| `print/` | `moc_treo_gio_meo.stl`, `.3mf` — đã đúng hướng in (nằm nghiêng) |
| `cad/` | `moc_treo_gio_meo.step`, `.obj` (tư thế lắp trên tường), `moc_treo_gio_meo_mau.glb` (có màu, gửi khách xem) |
| `images/` | 01 lắp đặt 4 góc · 02 iso · 03 bản màu 4 góc · 04 mặt cắt qua móc (x = 0) · 05 hướng in |
| `source/` | `moc_treo_gio_meo.forma` + `gen_profile.py` (sinh biên dạng từ tham số) |

## Danh mục vật tư

| # | Chi tiết | SL | Ghi chú |
|---|---|---|---|
| 1 | Móc | 1 | **PETG khuyến nghị**; ~25–35 g (thể tích 27.8 cm³) |
| 2 | Vít gỗ/vít tường Ø4, dài 30–35, đầu côn hoặc đầu dù | 3 | đầu vít ≤ Ø9 |
| 3 | Tắc kê nhựa Ø6 | 3 | tường gạch/bê tông |

## In

- Béc 0.4, lớp 0.2; **4–5 đường viền**; infill gyroid 40–50 %.
- **Nằm nghiêng** (cạnh đầu mèo xuống bàn): biên dạng chữ J nằm trong mặt lớp, lực uốn không tách lớp.
- Cần **tree support + brim** (cạnh tròn đầu mèo tiếp xúc bàn ít).
- Muốn có màu như ảnh 03: đổi sợi theo lớp hoặc sơn tay mắt/mũi/má/tai.

## Lắp

1. Đặt móc lên tường, đánh dấu 3 lỗ (trán + 2 lỗ dưới má). Khoan Ø6, đóng tắc kê.
2. Bắt đủ 3 vít, siết vừa tay (siết quá có thể nứt mặt mèo dày 6).

## Thông số kỹ thuật

| | |
|---|---|
| Kích thước | mặt mèo 60 × 68, dày 6; móc nhô 43; lòng móc rộng ~21 (y −12…−33), thành chặn cao 18 |
| Móc | biên dạng J dẹt rộng 14, dày 12; bo lõm gốc R7, bo trong R4, bo ngoài R8 |
| Vát | 0.8 × 45° đều mọi cạnh lộ |
| Lỗ vít | Ø4.4, hốc chìm Ø9 sâu ~1 |
| Ứng suất lớn nhất (5 kg × SF3 = 147 N) | **7.4 MPa** sau bo lõm (tiết diện 14 × 12); 4.2 MPa tại mặt mèo |
| Treo thường 5 kg | ~2.5 MPa (< 10 MPa ngưỡng chảy dão) |
| **Tải đề xuất** | **5 kg** |

## Bảng tinh chỉnh (`source/gen_profile.py`)

| Muốn | Sửa |
|---|---|
| Lòng móc rộng hơn (quai to) | `Y_IN`, `Y_OUT` (lùi ra xa tường) — tính lại σ, cánh tay đòn tăng |
| Móc chắc hơn | `T` (dày cánh) hoặc `B` (rộng móc); σ ∝ 1/(B·T²) |
| Thành chặn cao hơn | `Z_TIP` |

## Giới hạn đã biết

- Số liệu bền là **tính tay**, chưa in thử / treo thử.
- Khâu yếu là vít + tắc kê; tường thạch cao/vữa xốp cần tắc kê chuyên dụng.
- Nhìn thẳng chính diện, móc che một phần mũi mèo.
- PLA treo tải lâu có thể chảy dão → ưu tiên PETG.
