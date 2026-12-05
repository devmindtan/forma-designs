# Móc treo chữ J — v1.0.0 (2026-12-05)

Móc treo dán băng keo VHB (không khoan). Phần nhựa thiết kế theo tính toán lực; giới hạn tải là băng keo.

## Thư mục

| Thư mục | Nội dung |
|---|---|
| `print/` | `moc_treo.stl`, `.3mf` — đã đúng hướng in (nằm nghiêng, biên dạng chữ J xuống bàn) |
| `cad/` | `moc_treo.step`, `.glb`, `.obj` |
| `images/` | tư thế lắp trên tường (4 góc), hướng in |
| `source/` | `moc_treo.forma` + `gen_profile.py` (sinh biên dạng từ tham số) |

## Danh mục vật tư

| # | Chi tiết | SL | Ghi chú |
|---|---|---|---|
| 1 | Móc | 1 | **PETG khuyến nghị** (dẻo, không gãy giòn) hoặc PLA; ~26 g |
| 2 | Băng keo 2 mặt | 1 | 3M VHB 30×68, dày ~1.1 mm |

## In

- Béc 0.4, lớp 0.2; **4 đường viền**; infill 40%.
- **Nằm nghiêng**: mặt chữ J úp xuống bàn → lực uốn nằm trong mặt lớp (không tách lớp). Không cần support.

## Lắp

1. Lau sạch bằng cồn. Dán VHB lên mặt sau đế, ép chặt.
2. Ép lên tường ~30 giây, **chờ 24 h** rồi mới treo.

## Thông số kỹ thuật

| | |
|---|---|
| Kích thước | đế 30 × 68 × 5; móc nhô 31.4; họng 20; miệng móc cao 52 |
| Cánh móc | dày 9 → 6 (thuôn), uốn R11; gờ đỡ bo lõm R12 dưới gốc |
| Vát | 0.8 × 45° đều |
| Ứng suất lớn nhất (3 kg × SF3) | ~4.7 MPa (PLA in XY 40–50 MPa) |
| **Tải treo lâu dài** | **~0.36 kg** — giới hạn bởi băng keo (quy tắc 3M: ~0.45 kg / 2580 mm²) |

## Giới hạn đã biết

- Nhựa chịu được ~3 kg, nhưng keo thì không: treo nặng lâu ngày keo sẽ bong. Muốn treo nặng → đế to hơn hoặc bắt vít (xem `archive/v0.3_2-lo-vit.forma`).
- Tường sơn bong / vữa xốp / giấy dán tường bám kém.
