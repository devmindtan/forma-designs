# banh-xich-robot v1.0.0 — xe xích robot leo địa hình (~17 cm)

Phát hành 2026-12-10. Xe tăng nhỏ chạy 2 motor TT vàng 1:48, ESP32-C3 mini + L298N, pin 2 × 18650. **Chưa có camera.**
**Chưa in thử** — các kích thước motor/mạch là giả định (xem "Giới hạn đã biết").

## Chi tiết (BOM in)
| # | Chi tiết | File | SL cả xe |
|---|---|---|---|
| 1 | Mắt xích (track link) bước 10, rộng 20, gai 2.5 | `mat_xich` | 72 (+4 dự phòng) |
| 2 | Bánh sao (drive sprocket) 10 răng, lắp trục TT | `banh_sao` | 2 |
| 3 | Bánh dẫn (idler) trước, căng xích | `banh_dan` | 2 |
| 4 | Bánh tì (road wheel) | `banh_do` | 6 |
| 5 | Thân (hull) | `khung` | 1 |
| 6 | Nắp thân (top deck) | `mat_tren` | 1 |
| 7 | Tháp (turret) chụp hộp pin, khay ESP32-C3 | `thap` | 1 |
| 8 | Nắp bịt chốt — tấm 156 cái | `nap_chot` | 1 tấm (144 dùng) |

File in đã xoay hướng in: `print/stl/`, `print/3mf/`. CAD: `cad/*.step` từng chi tiết, lắp ráp `cad/banh_xich_robot_lap_rap.step|glb|obj`.

## Vật tư mua
- Filament 1.75 làm chốt: 72 đoạn × **18.7 mm** (cắt bằng, không hơ đầu).
- 144 nắp bịt chốt `nap_chot` Ø3.3 × 0.6 (in sẵn 156 cái trên 1 tấm, `work/in/stl/nap_chot.stl`), dán keo 502 vào hốc Ø3.6 hai mặt ngoài mắt xích — nằm phẳng mặt, không vướng mặt bích bánh.
- 2 motor TT vàng 1:48 hai trục; 2 vít M2 × 8 (vít đi kèm bánh xe TT) giữ bánh sao vào trục — vặn từ mặt ngoài, đầu vít chìm trong hốc Ø4.5.
- 6 vít M3 × 35 làm trục bánh tì (bắt ren thẳng vào thân, nhỏ keo khoá ren); 2 bộ M3 × 35 + tán + long đền cho bánh dẫn.
- 6 vít M3 × 8 (nắp), 2 vít M3 × 10 (tháp, từ dưới nắp lên), 4 vít M2.5 × 6 (L298N).
- Hộp pin 2 × 18650, L298N, ESP32-C3 mini.

## In
- PETG (khuyên dùng cho xích) hoặc PLA, lớp 0.2, 3–4 vách, infill 30–40 %.
- Mắt xích in nằm nghiêng, trục chốt dựng đứng (lỗ tròn, lực kéo nằm trong lớp). Thân in đứng (sàn trên bàn). Nắp thân in úp. Tháp in đứng, không support.
- Tấm nắp bịt chốt: lớp 0.2, lớp đầu chậm, bật brim nếu nắp bong.
- **In thử 3–4 mắt xích trước** để kiểm chốt filament khít trong tai ngoài (lỗ Ø1.95) và khớp gập trơn (lỗ Ø2.2).

## Lắp ráp
1. Xích: cắt 72 đoạn filament 1.75 dài 18.7. Lồng tai giữa của mắt này vào 2 tai ngoài mắt kia, xỏ chốt, chấm keo 502 vào hốc Ø3.6 hai đầu rồi ấn nắp bịt phẳng mặt. 36 mắt/bên, khép vòng bằng chốt cuối.
2. Motor TT bỏ vào 2 ngăn trong thân, trục xuyên lỗ hông. Lắp bánh sao vào trục, vặn vít M2 × 8 từ mặt ngoài (đầu vít chìm trong hốc Ø4.5).
3. Bánh tì: vít M3 × 35 làm trục, bắt ren thẳng vào thân, nhỏ keo khoá ren.
4. Bánh dẫn: M3 × 35 + long đền + tán trong rãnh căng ±4 — kéo ra trước tới khi xích căng rồi siết.
5. L298N bắt 4 vít M2.5 × 6 lên trụ phía trước. Nắp thân 6 vít M3 × 8 (gân nắp ép giữ motor).
6. Hộp pin 2 × 18650 trên nắp, tháp chụp lên (2 vít M3 × 10 từ dưới nắp), ESP32-C3 mini trên khay nóc.

## Thông số kỹ thuật
- Dài ~172 (kể xích), rộng ~110, cao ~77. Thân x −17..138 nằm gọn trong vòng xích (−22..150).
- **Leo địa hình:** bánh dẫn trước cao hơn bánh tì 15.5 mm → xích trước dốc lên; gầm thân 16.75 mm; gai bám 2.5.
- Vòng xích 36 mắt/bên, đã kiểm bằng dây cung bước 10; căng bằng rãnh ±4 ở bánh dẫn.
- Lắp cả xe (xích 2 bên, 10 bánh, thân, nắp, tháp + khối giả motor/pin/mạch): lint 0.
- **Giả định chưa đo:** motor TT 70 × 22.5 × 18.8 (trục cách đầu hộp số ~11, giữa chiều cao); lỗ L298N 37 × 37; ESP32-C3 mini ≤ 35 × 26.5.

## Tinh chỉnh
| Hiện tượng | Chỉnh |
|---|---|
| Chốt lỏng trong tai ngoài | Nhỏ keo 502 (nắp bịt đã chặn 2 đầu); bản vá: lỗ tai ngoài Ø1.9 |
| Khớp xích rít/kẹt | Lỗ tai giữa Ø2.2 → Ø2.3 |
| Bánh sao lỏng trên trục | Siết vít M2 × 8; nếu trục ngắn hơn giả định → đo trục, chỉnh độ sâu lỗ D (z 23.7) |
| Xích chùng | Kéo bánh dẫn ra trước trong rãnh ±4; vẫn chùng → bỏ 1 mắt |

## Giới hạn đã biết
- Motor TT 70 × 22.5 × 18.8, trục lọt vào bánh sao ~6.5, lỗ tâm trục nhận vít M2: **giả định, chưa đo**.
- Lỗ L298N 37 × 37, ESP32-C3 mini ≤ 35 × 26.5: **giả định**.
- Chưa có camera (ESP32-C3 không đọc được OV2640/OV5640) — bản sau dùng ESP32-CAM + đầu xoay 2 servo.

## Ảnh
01 lắp 4 góc · 02 iso · 03 nhìn ngang · 04 mặt cắt dọc giữa xe · 05 chi tiết vít M2 × 8 ở bánh sao · 06 chi tiết chốt + nắp bịt · 07 các chi tiết (iso) · 08 tách rời đánh số.
