# banh-xich-robot — xe xích robot nhỏ (~16 cm, motor TT, ESP32-C3 + L298N)

Bộ xích kiểu mắt rời + chốt filament cho xe robot/RC dài ~15 cm, kéo bằng motor TT vàng.

**Trạng thái:** nháp v0.7 (xe tăng leo địa hình, **chưa có camera**; đầu camera để dành ở `archive/v0.4_dau-camera-2-truc.forma`) — chưa phát hành, chưa in thử.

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
- Filament 1.75 làm chốt: 72 đoạn × **18.7 mm** (cắt bằng, không hơ đầu).
- 144 nắp bịt chốt `nap_chot` Ø3.3 × 0.6 (in sẵn 156 cái trên 1 tấm, `work/in/stl/nap_chot.stl`), dán keo 502 vào hốc Ø3.6 hai mặt ngoài mắt xích — nằm phẳng mặt, không vướng mặt bích bánh.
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

## In
- PETG/PLA, lớp 0.2, 3–4 vách. Mắt xích in đứng. Thân in đứng (sàn trên bàn). Nắp in úp. Tháp in đứng, không support.

## Camera (để sau)
ESP32-C3 không đọc được camera OV2640/OV5640 (không có cổng DVP, không PSRAM). Khi làm camera: thêm ESP32-CAM (khuyên dùng) gắn trên đầu xoay 2 servo, C3 vẫn lái motor.

## Firmware & điều khiển
Mã nguồn tách repo riêng: `~/Documents/code/banh-xich-robot-firmware` (GitHub: `devmindtan/banh-xich-robot-firmware`, khi đã đẩy lên).
ESP32-C3 + L298N, điều khiển bằng trình duyệt điện thoại qua Wi-Fi (http://192.168.4.1). Bảng đấu dây ở README repo đó.
