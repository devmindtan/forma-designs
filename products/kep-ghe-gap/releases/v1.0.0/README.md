# Kẹp giữ ghế gấp dán tường — v1.0.0 (2026-12-05)

Ghế gấp dựng sát tường; ống khung trên cùng ấn vào ngàm chữ C dán VHB → ghế không đổ ra.

## Thư mục

| Thư mục | Nội dung |
|---|---|
| `print/` | `kep_ghe.stl`, `.3mf` — đúng hướng in (biên dạng chữ C nằm trên bàn) |
| `cad/` | `.step`, `.glb`, `.obj` |
| `images/` | lắp trên tường có ống ghế (4 góc), hướng in |
| `source/` | `kep_ghe.forma` + `gen_profile.py` (đổi `D` cho ống khác cỡ) |

## Vật tư

| # | Chi tiết | SL | Ghi chú |
|---|---|---|---|
| 1 | Kẹp | 1 | **PETG khuyến nghị**, ~11 g |
| 2 | Băng keo 3M VHB 60×25 | 1 | dày ~1 mm |

## In

Béc 0.4, lớp 0.2, 3–4 viền, infill 30–40%. Biên dạng nằm trên bàn → càng uốn trong mặt lớp, không support.

## Lắp & dùng

1. Dựng ghế gấp sát tường, đánh dấu chiều cao ống khung trên cùng.
2. Lau cồn, dán VHB, ép 30 s lên tường sao cho miệng ngàm hướng ra ngoài, nằm ngang theo ống. **Chờ 24 h.**
3. Đẩy lưng ghế vào ngàm (nghe "tách"). Rút: kéo thẳng ra, không bẻ ngang.

## Thông số kỹ thuật

| | |
|---|---|
| Ống khung | Ø22 — lỗ Ø22.7 (khe 0.35/phía) |
| Miệng ngàm | 19.0 → mỗi càng cong 1.5 |
| Càng | dày 2.2, rộng 25, dài ~19; ε = 1.34% (PLA đứt 4–8%) |
| Lực ấn vào / rút ra | ~70 N (~7 kg) |
| Đế | 60 × 25 × 4, bo lõm R3 ở chân càng |

## Bảng tinh chỉnh (`gen_profile.py`)

| Muốn | Sửa |
|---|---|
| Ống cỡ khác | `D` |
| Ấn nhẹ hơn | tăng miệng (9.5 → 9.75 trong công thức `ao`), lực ~45 N |
| Chặt hơn | `t` 2.2 → 2.5 (lực ~1.4×, ε tăng) |

## Giới hạn đã biết

- Ống < 21 mm: giữ yếu — đổi `D`.
- Phản hồi in thử: _(chưa có)_
