# banh-xich-robot — xe xích robot nhỏ (~16 cm, motor TT, ESP32-C3 + L298N)

Bộ xích kiểu mắt rời + chốt filament cho xe robot/RC dài ~15 cm, kéo bằng motor TT vàng.

**Trạng thái:** nháp v0.4 (xe tăng leo địa hình + đầu camera xoay 2 trục) — chưa phát hành, chưa in thử.

## Chi tiết
| # | Chi tiết | SL cả xe |
|---|---|---|
| 1 | `mat_xich` — mắt xích bước 10, rộng 20, gai bám 2.5 | 72 (+4 dự phòng) |
| 2 | `banh_sao` — bánh sao 10 răng, trục TT | 2 |
| 3 | `banh_dan` — bánh dẫn hướng trước (nâng cao), căng xích | 2 |
| 4 | `banh_do` — bánh tì dưới gầm | 6 |
| 5 | `khung` — thân xe: 2 ngăn motor, L298N phía trước, mũi vát | 1 |
| 6 | `mat_tren` — nắp thân, gân ép motor | 1 |
| 7 | `thap` — tháp chụp hộp pin, khay ESP32-C3 mini + hộp servo xoay ngang trên nóc | 1 |
| 8 | `xoay_ngang` — mâm xoay trái/phải, mang servo lên/xuống | 1 |
| 9 | `dau_cam` — hộp camera OV2640/OV5640, nghiêng lên/xuống | 1 |

File in: `work/in/stl|3mf/`.

## Vật tư
- Filament 1.75 làm chốt: 72 đoạn × 20 mm, hơ 2 đầu.
- 2 motor TT; 2 vít M2 giữ bánh sao vào trục.
- 6 vít M3 × 35 làm trục bánh tì (bắt ren thẳng vào thân, nhỏ keo khoá ren); 2 bộ M3 × 35 + tán + long đền cho bánh dẫn.
- 6 vít M3 × 8 (nắp), 2 vít M3 × 10 (tháp, từ dưới nắp lên), 4 vít M2.5 × 6 (L298N).
- Hộp pin 2 × 18650, L298N, ESP32-C3 mini.
- Đầu camera: 2 servo SG90 (kèm càng + vít), 4 vít M2 tự ren bắt tai servo, 1 vít M3 × 10 + nylock làm chốt nghiêng, module OV2640/OV5640 **cáp dài ≥ 75 mm**.

## Thông số
- Dài ~172 (kể xích), rộng ~110, cao ~77. Thân x −17..138 nằm gọn trong vòng xích (−22..150).
- **Leo địa hình:** bánh dẫn trước cao hơn bánh tì 15.5 mm → xích trước dốc lên; gầm thân 16.75 mm; gai bám 2.5.
- Vòng xích 36 mắt/bên, đã kiểm bằng dây cung bước 10; căng bằng rãnh ±4 ở bánh dẫn.
- Lắp cả xe (xích 2 bên, 10 bánh, thân, nắp, tháp + khối giả motor/pin/mạch): lint 0.
- Đầu camera: xoay ngang theo servo (~180°), nghiêng −60…+60° (đã quét: không chạm). Tâm ống kính cao ~125 mm trên mặt đất.
- **Giả định chưa đo:** SG90 22.5 × 12.2 × 22.7 (tai 32.2, lỗ tai 27.5, trục cách đầu 5.9); thân ống kính camera 8.5 × 8.5; motor TT 70 × 22.5 × 18.8 (trục cách đầu hộp số ~11, giữa chiều cao); lỗ L298N 37 × 37; ESP32-C3 mini ≤ 35 × 26.5.

## In
- PETG/PLA, lớp 0.2, 3–4 vách. Mắt xích in đứng. Thân in đứng (sàn trên bàn). Nắp in úp. Tháp in đứng, không support. Mâm xoay in đứng (đĩa trên bàn). Hộp camera in nằm (mặt tay chốt xuống bàn).
