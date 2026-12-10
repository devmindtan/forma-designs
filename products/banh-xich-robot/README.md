# banh-xich-robot — bánh xích cho xe robot nhỏ (~15 cm, motor TT)

Bộ xích kiểu mắt rời + chốt filament cho xe robot/RC dài ~15 cm, kéo bằng motor TT vàng.

**Trạng thái:** nháp v0.1 — chưa phát hành, chưa in thử.

## Chi tiết (mỗi bên xe)
| # | Chi tiết | SL / bên | SL cả xe |
|---|---|---|---|
| 1 | `mat_xich` — mắt xích bước 10, rộng 20 | 30 (+2 dự phòng) | 64 |
| 2 | `banh_sao` — bánh sao 10 răng Ø34, lắp trục TT | 1 | 2 |
| 3 | `banh_dan` — bánh dẫn hướng, trục vít M3 | 1 | 2 |

File in: `work/in/stl|3mf/`.

## Vật tư
- Filament 1.75 làm chốt: 30 đoạn × 20 mm mỗi bên, hơ nóng 2 đầu cho nở chặn.
- 2 motor TT vàng; vít M2 tự ren giữ bánh sao vào trục.
- Vít M3 × 30 + nylock + long đền làm trục bánh dẫn (lỗ Ø3.3, quay tự do).

## Thông số
- Bước xích 10, rộng 20, dày 8.5 (gai bám 1.5). Khớp: tai ngoài lỗ Ø1.95 (ôm chặt chốt), tai giữa Ø2.2 (xoay).
- Bánh sao: đường kính bước 32.4, hõm răng ôm tai xích Ø5, ăn sâu ~3.3 mm.
- Khoảng cách tâm bánh sao – bánh dẫn **100 mm** với 30 mắt; làm rãnh trục bánh dẫn ±3 mm trên khung để căng xích.
- Đã kiểm tra: vòng 30 mắt quấn quanh 2 bánh không chạm nhau (lint 0).

## In
- PETG hoặc PLA, lớp 0.2, 3–4 vách.
- Mắt xích in **đứng** (lỗ chốt thẳng đứng → tròn, đúng cỡ; lực kéo nằm trong mặt lớp). Bánh: mặt bích dưới nằm trên bàn, mặt bích trên vát 45° → không support.
