# xe-tang-robot — xe xích robot nhỏ (~16 cm, motor TT, ESP32-C3 + L298N)

Bộ xích kiểu mắt rời + chốt filament cho xe robot/RC dài ~15 cm, kéo bằng motor TT vàng.

Tên cũ: `banh-xich-robot` (đổi 2026-12-10; tag `banh-xich-robot/v1.0.0` giữ nguyên). Firmware: `~/Documents/code/xe-tang-robot-firmware`.

**Phiên bản hiện hành:** v1.0.0 (2026-12-10) — `releases/v1.0.0/`. Đang làm: nháp v1.1 (vát đuôi thân, bỏ nắp bịt chốt). Xe tăng leo địa hình, **chưa có camera**; chưa in thử.

## Chi tiết
| # | Chi tiết | SL cả xe |
|---|---|---|
| 1 | `mat_xich` — mắt xích bước 10, rộng 20, gai bám 2.5 | 72 (+4 dự phòng) |
| 2 | `banh_sao` — bánh sao 10 răng, trục TT | 2 |
| 3 | `banh_dan` — bánh dẫn hướng trước (nâng cao), căng xích | 2 |
| 4 | `banh_do` — bánh tì dưới gầm | 6 |
| 5 | `khung` — thân xe: 2 ngăn motor, L298N phía trước, mũi vát | 1 |
| 6 | `mat_tren` — nắp thân, gân ép motor | 1 |
| 7 | `thap` — tháp chụp hộp pin, khay ESP32-C3 mini trên nóc | 1 |

File in: `work/in/stl|3mf/`.

## Vật tư
- Filament 1.75 làm chốt: 72 đoạn × 20 mm, hơ bè 2 đầu (bỏ nắp bịt từ nháp v1.1).
- 2 motor TT vàng 1:48 hai trục; 2 vít M2 × 8 (vít đi kèm bánh xe TT) giữ bánh sao vào trục — vặn từ mặt ngoài, đầu vít chìm trong hốc Ø4.5.
- 6 vít M3 × 35 làm trục bánh tì (bắt ren thẳng vào thân, nhỏ keo khoá ren); 2 bộ M3 × 35 + tán + long đền cho bánh dẫn.
- 6 vít M3 × 8 (nắp), 2 vít M3 × 10 (tháp, từ dưới nắp lên), 4 vít M2.5 × 6 (L298N).
- Hộp pin 2 × 18650, L298N, ESP32-C3 mini.

## Thông số
- Dài ~172 (kể xích), rộng ~110, cao ~77. Thân x −17..138 nằm gọn trong vòng xích (−22..150).
- **Leo địa hình:** bánh dẫn trước cao hơn bánh tì 15.5 mm → xích trước dốc lên; gầm thân 16.75 mm; gai bám 2.5.
- Vòng xích 36 mắt/bên, đã kiểm bằng dây cung bước 10; căng bằng rãnh ±4 ở bánh dẫn.
- Lắp cả xe (xích 2 bên, 10 bánh, thân, nắp, tháp + khối giả motor/pin/mạch): lint 0.
- **Giả định chưa đo:** motor TT 70 × 22.5 × 18.8 (trục cách đầu hộp số ~11, giữa chiều cao); lỗ L298N 37 × 37; ESP32-C3 mini ≤ 35 × 26.5.

## Lưu ý — bánh quay tự do (chưa xử lý)
Chỉ bánh sao gắn chặt trục motor. Bánh dẫn (2) và bánh tì (6) **quay tự do** quanh vít M3 × 35 cố định (lỗ Ø3.3, khe ~0.15/phía), xích kéo chúng quay.
Hiện bánh quay trực tiếp trên **phần ren** của vít → lâu ngày mòn lỗ, rít. Phương án (sẽ tính sau):
1. Vít M3 **ren lửng**, đoạn trơn nằm đúng chỗ bánh — không sửa thiết kế (khuyên dùng).
   → **Người dùng đã mua M3 × 35 ren lửng (2026-12-11).** Cần đo chiều dài đoạn trơn để chỉnh lỗ bánh (lỗ Ø3.3 ôm đoạn trơn, mở rộng phần nằm trên ren).
   Lưu ý thêm: (a) vít 35 ló ~1.5–2 mm vào ngăn motor ở bánh tì x 32 — kiểm khi lắp; (b) moay-ơ 28.8 kẹp giữa đầu vít và thành → siết vừa đủ + keo khoá ren, hoặc thêm ống lót.
2. Lót **ống đồng Ø3/Ø4** — mở lỗ bánh lên Ø4.1.
3. **Vòng bi MR63** (3 × 6 × 2.5) 1–2 cái/bánh — sửa moay-ơ bánh.

## In
- PETG/PLA, lớp 0.2, 3–4 vách. Mắt xích in đứng. Thân in đứng (sàn trên bàn). Nắp in úp. Tháp in đứng, không support.

## Camera (để sau)
ESP32-C3 không đọc được camera OV2640/OV5640 (không có cổng DVP, không PSRAM). Khi làm camera: thêm ESP32-CAM (khuyên dùng) gắn trên đầu xoay 2 servo, C3 vẫn lái motor.
