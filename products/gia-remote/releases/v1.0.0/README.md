# gia-remote v1.0.0 — 2026-12-06

Giá dán tường giữ remote máy lạnh (remote 58 × 19 mm). Túi hở trên, thả remote vào; mặt trước khoét chữ U để thấy nút và rút ra bằng hai ngón.

## BOM
| Chi tiết | SL | File |
|---|---|---|
| Giá | 1 | `print/gia_remote.stl` / `.3mf` |
| Băng keo VHB (3M 4910/5952…) | ~60 × 60 mm | mua |

## Thông số in
- PLA hoặc PETG, béc 0.4, lớp 0.2, 3 vách, infill 20%.
- Hướng in: **nằm ngửa, tấm lưng úp xuống bàn** (file đã xoay). Không cần support.
- ~25 cm³ nhựa.

## Lắp & dùng
1. Lau sạch tường bằng cồn, dán VHB lên mặt lưng (tránh dán đè lỗ tổ ong cũng được), ép 30 s, chờ 24 h.
2. Thả remote vào túi, đầu có nút hướng ra ngoài; rút ra bằng hai ngón qua khe chữ U.

## Thông số kỹ thuật
| | |
|---|---|
| Remote | 58 × 19 (đo), dài bất kỳ (túi sâu ~60) |
| Hốc | 59 × 21: khe 0.5/phía ngang, 1 trước/sau |
| Thành / đáy / lưng | 2.2 / 2.2 / 3 |
| Ngoài | 63.4 × 25.7 × 84 (đỉnh lưng bo cung) |
| Vát | mép ngoài, chữ U, mặt sau lưng 0.8; miệng trong không vát |
| Trang trí | bông tuyết khắc chìm 0.6 hai hông, 1.5 trên cung lưng; 46 lỗ lục giác xuyên lưng |

## Tinh chỉnh
| Hiện tượng | Sửa trong `source/gen_gia_remote.py` |
|---|---|
| Remote chật/lỏng | `W` (rộng hốc), `D` (dày hốc) rồi chạy lại script |
| Remote dài, dễ nghiêng | tăng `H` (độ sâu túi) |

## Giới hạn đã biết
- Chưa in thử. Remote có hộc pin phình hoặc góc vuông có thể chật hơn mô phỏng (mẫu thử góc bo R5).
- Lỗ tổ ong giảm diện tích dán VHB (ước ~15%), vẫn dư cho tải một remote.
