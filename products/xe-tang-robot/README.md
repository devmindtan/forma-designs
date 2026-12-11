# xe-tang-robot — xe xích robot nhỏ (~16 cm, motor TT, ESP32-C3 + L298N)

Bộ xích kiểu mắt rời + chốt filament cho xe robot/RC dài ~15 cm, kéo bằng motor TT vàng.

Tên cũ: `banh-xich-robot` (đổi 2026-12-10; tag `banh-xich-robot/v1.0.0` giữ nguyên). Firmware: `~/Documents/code/xe-tang-robot-firmware`.

**Phiên bản hiện hành:** v1.0.0 (2026-12-10) — `releases/v1.0.0/`. Đang làm: nháp v1.19 — 4 trục thép Ø3 xuyên thân + núm in giữ đầu, bánh dẫn cố định, motor đo thật + vít M3 × 29 giữ motor, thân rộng 60.2, vát đuôi mặt ngoài. Xe tăng leo địa hình, **chưa có camera**; chưa in thử.

## Chi tiết
| # | Chi tiết | SL cả xe |
|---|---|---|
| 1 | `mat_xich` — mắt xích bước 10, rộng 20, gai bám 2.5 | 72 (+4 dự phòng) |
| 2 | `banh_sao` — bánh sao 10 răng, trục TT | 2 |
| 3 | `banh_dan` — bánh dẫn hướng trước (nâng cao), căng xích | 2 |
| 4 | `banh_do` — bánh tì dưới gầm | 6 |
| 5 | `khung` — thân xe: 2 ngăn motor, L298N phía trước, mũi vát | 1 |
| 8 | `nap_truc` — núm giữ đầu trục kiểu đầu bu-lông lục giác + chóp, lỗ Ø3.1 | 8 |
| 9 | `nap_sao` — núm che vít bánh sao, chốt Ø4.45 ép vào hốc | 2 |
| 6 | `mat_tren` — nắp thân, gân ép motor | 1 |
| 7 | `thap` — tháp chụp hộp pin, khay ESP32-C3 mini trên nóc | 1 |

File in: `work/in/stl|3mf/`.

## Vật tư
- Filament 1.75 làm chốt: 72 đoạn × 20 mm, hơ bè 2 đầu (bỏ nắp bịt từ nháp v1.1).
- 2 motor TT vàng 1:48 hai trục (**cắt bớt trục phía trong ≥ 2.5 mm**); 4 vít M3 × 29 + 4 tán M3 giữ motor vào thành; 2 vít M2 × 8 (vít đi kèm bánh xe TT) giữ bánh sao vào trục — vặn từ mặt ngoài, đầu vít chìm trong hốc Ø4.5.
- 4 **trục thép tròn Ø3 dài 124.5 mm** (3 cặp bánh tì + 1 cặp bánh dẫn); 2 đầu mỗi trục giữ bằng **núm in `nap_truc`** (8 cái, ép chặt, keo 502 nếu lỏng).
- 8 tán M3 **khoá vít vào thân** (6 bánh tì + 2 bánh dẫn) — đầu vít không ép bánh nên bánh quay tự do; + 2 tán + long đền cho rãnh căng bánh dẫn.
- 6 vít M3 × 8 (nắp), 2 vít M3 × 10 (tháp, từ dưới nắp lên), 4 vít M2.5 × 6 (L298N).
- Hộp pin 2 × 18650, L298N, ESP32-C3 mini.

## Thông số
- Dài ~172 (kể xích), rộng ~118, cao ~77. Thân x −17..138 nằm gọn trong vòng xích (−22..150).
- **Leo địa hình:** bánh dẫn trước cao hơn bánh tì 15.5 mm → xích trước dốc lên; gầm thân 16.75 mm; gai bám 2.5.
- Vòng xích 36 mắt/bên, đã kiểm bằng dây cung bước 10; căng bằng rãnh ±4 ở bánh dẫn.
- Lắp cả xe (xích 2 bên, 10 bánh, thân, nắp, tháp + khối giả motor/pin/mạch): lint 0.
- Motor TT **đã đo** (2026-12-11): 70 × 18.8 × 22.5, mặt hộp số 18.8 (đã cắt vấu thừa); đầu phía lon motor dài 28.5 to hơn 1 mm mỗi bên, trục ra 8 từ mặt hộp số, lỗ M3 cách 17.5 / cách trục 21.
- **Giả định chưa đo:** lỗ L298N 37 × 37; ESP32-C3 mini ≤ 35 × 26.5.

## Bánh quay tự do
Chỉ bánh sao gắn chặt trục motor. 6 bánh tì và 2 bánh dẫn quay tự do trên **4 trục thép Ø3 xuyên ngang thân** (nháp v1.19), mỗi thanh mang 1 bánh mỗi bên. Phía trong: moay-ơ bánh tì tỳ vào vấu ngoài thân, bánh dẫn tỳ vào thành. Phía ngoài: núm in ép chặt vào đầu trục, chừa rơ dọc ~0.3 → bánh không bị ép. Bánh dẫn **cố định** (không có rãnh căng), vị trí tính cho bước xích 10.04. Nếu sau này muốn trơn hơn: vòng bi MR63.

## In
- PETG/PLA, lớp 0.2, 3–4 vách. Mắt xích in đứng. Thân in đứng (sàn trên bàn). Nắp in úp. Tháp in đứng, không support.

## Camera (để sau)
ESP32-C3 không đọc được camera OV2640/OV5640 (không có cổng DVP, không PSRAM). Khi làm camera: thêm ESP32-CAM (khuyên dùng) gắn trên đầu xoay 2 servo, C3 vẫn lái motor.
