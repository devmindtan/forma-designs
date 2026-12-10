# banh-xich-robot — xe xích robot nhỏ (~16 cm, motor TT, ESP32-C3 + L298N)

Bộ xích kiểu mắt rời + chốt filament cho xe robot/RC dài ~15 cm, kéo bằng motor TT vàng.

**Trạng thái:** nháp v0.2 (thêm khung xe) — chưa phát hành, chưa in thử.

## Chi tiết (mỗi bên xe)
| # | Chi tiết | SL / bên | SL cả xe |
|---|---|---|---|
| 1 | `mat_xich` — mắt xích bước 10, rộng 20 | 30 (+2 dự phòng) | 64 |
| 2 | `banh_sao` — bánh sao 10 răng Ø34, lắp trục TT | 1 | 2 |
| 3 | `banh_dan` — bánh dẫn hướng, trục vít M3 | 1 | 2 |
| 4 | `khung` — thân xe 158 × 53 × 25.5: 2 ngăn motor + ngăn pin | — | 1 |
| 5 | `dai_motor` — thanh đè giữ 2 motor | — | 1 |
| 6 | `mat_tren` — nắp: 4 trụ L298N + khay ESP32-C3 mini | — | 1 |

File in: `work/in/stl|3mf/`.

## Vật tư
- Filament 1.75 làm chốt: 30 đoạn × 20 mm mỗi bên, hơ nóng 2 đầu cho nở chặn.
- 2 motor TT vàng; vít M2 tự ren giữ bánh sao vào trục.
- Vít M3 × 35 + tán M3 + long đền làm trục bánh dẫn (2 bộ; tán trượt trong rãnh lõm mặt ngoài khung để căng xích).
- 6 vít M3 × 8 (nắp, thanh đè) bắt thẳng vào lỗ Ø2.8 trên đỉnh thành khung; 4 vít M2.5 × 6 cho L298N.
- Hộp pin 2 × 18650 (77 × 41 × 20), L298N, ESP32-C3 mini, keo 2 mặt / xốp dán.

## Thông số
- Bước xích 10, rộng 20, dày 8.5 (gai bám 1.5). Khớp: tai ngoài lỗ Ø1.95 (ôm chặt chốt), tai giữa Ø2.2 (xoay).
- Bánh sao: đường kính bước 32.4, hõm răng ôm tai xích Ø5, ăn sâu ~3.3 mm.
- Khoảng cách tâm bánh sao – bánh dẫn **100 mm** với 30 mắt; làm rãnh trục bánh dẫn ±3 mm trên khung để căng xích.
- Đã kiểm tra: vòng 30 mắt quấn quanh 2 bánh không chạm nhau (lint 0).

## In
- PETG hoặc PLA, lớp 0.2, 3–4 vách.
- Mắt xích in **đứng** (lỗ chốt thẳng đứng → tròn, đúng cỡ; lực kéo nằm trong mặt lớp). Bánh: mặt bích dưới nằm trên bàn, mặt bích trên vát 45° → không support.

## Khung xe (v0.2)
- Trục bánh cao 22.2, gầm 8 mm. Xe dài ~165, rộng ~110 (tính xích).
- 2 motor TT nằm dọc xe ở đuôi, trục ra 2 bên qua lỗ Ø8; thanh đè (5) ép từ trên. Pin nằm ngăn trước; nắp (6) mang mạch, tháo 4 vít để thay pin.
- **Giả định chưa đo (kiểm tra khi có linh kiện):** motor TT 70 × 22.5 × 18.8, trục cách đầu hộp số ~11, giữa chiều cao; lỗ L298N cách 37 × 37; ESP32-C3 mini ≤ 35 × 26.5.
