# xe-tang-robot v1.1.0 — xe tăng xích robot leo địa hình (~18 cm)

Phát hành 2026-12-11 (gộp nháp sau v1.0.0). Xe tăng nhỏ chạy 2 motor TT vàng 1:48 hai trục, ESP32-C3 mini + L298N, pin 2 × 18650. **Chưa có camera. Chưa in thử.**

Thay đổi chính so với v1.0.0: kích thước motor đo thật + vít M3 × 29 giữ motor, thân rộng 60.2, **4 trục thép Ø3 xuyên thân** thay vít từng bánh, bánh dẫn **cố định** (bỏ rãnh căng), núm in giữ đầu trục và che vít bánh sao, bỏ nắp bịt chốt, vát đuôi mặt ngoài. Không lắp lẫn với v1.0.0 (thân, bánh, nắp đổi kích thước).

## Chi tiết (BOM in)
| # | Chi tiết | File | SL cả xe |
|---|---|---|---|
| 1 | Mắt xích bước 10, rộng 20, gai 2.5 | `mat_xich` | 72 (+4 dự phòng) |
| 2 | Bánh sao 10 răng, lắp trục TT | `banh_sao` | 2 |
| 3 | Bánh dẫn (trước, cố định) | `banh_dan` | 2 |
| 4 | Bánh tì | `banh_do` | 6 |
| 5 | Thân | `khung` | 1 |
| 6 | Nắp thân | `mat_tren` | 1 |
| 7 | Tháp chụp hộp pin, khay ESP32-C3 | `thap` | 1 |
| 8 | Núm giữ đầu trục (đầu lục giác + chóp), lỗ Ø3.1 | `nap_truc` | 8 |
| 9 | Núm che vít bánh sao, chốt Ø4.45 | `nap_sao` | 2 |

File in đã xoay hướng in: `print/stl/`, `print/3mf/`. CAD: `cad/*.step` từng chi tiết; lắp ráp `cad/xe_tang_robot_lap_rap.step|glb|obj`. Nguồn: `source/banh_xich.forma` (chi tiết), `source/lap_rap.forma` (cảnh lắp ráp), `source/gen_xich.py` (tính vòng xích).

## Vật tư mua
- Filament 1.75 làm chốt xích: 72 đoạn × 20 mm, hơ bè 2 đầu.
- 2 motor TT vàng 1:48 hai trục — **cắt bớt trục phía trong ≥ 2.5 mm** (2 trục trong chồng nhau ~4 mm). Cắt bỏ các vấu nhỏ thừa trên mặt hộp số.
- 4 vít M3 × 29 + 4 tán M3: giữ motor vào thành (từ mặt ngoài thành, tán áp mặt trong motor).
- 2 vít M2 × 8 (đi kèm bánh TT) giữ bánh sao vào trục.
- 4 **trục thép tròn Ø3 dài 124.5 mm**.
- 6 vít M3 × 8 (nắp), 2 vít M3 × 10 (tháp), 4 vít M2.5 × 6 (L298N).
- Hộp pin 2 × 18650, L298N, ESP32-C3 mini.

## In
- PETG (khuyên dùng cho xích) hoặc PLA, lớp 0.2, 3–4 vách, infill 30–40 %.
- Mắt xích in nằm nghiêng, trục chốt dựng đứng. Thân in đứng (đáy phẳng trên bàn). Nắp in úp. Tháp in đứng, không support.
- `nap_truc` in chân xuống, chóp lên. `nap_sao` in đứng trên chốt (vành chìa ~2 mm, mặt dưới hơi xù — không ảnh hưởng).
- **In thử trước:** 3–4 mắt xích (chốt filament), 1 `nap_truc` (độ ép lên trục Ø3), 1 đoạn thân có lỗ trục nếu máy in lỗ hay hụt.

## Lắp ráp
1. Xích: 72 đoạn filament 20 mm, lồng tai giữa vào 2 tai ngoài, xỏ chốt, hơ bè 2 đầu. 36 mắt/bên.
2. Motor: cắt vấu thừa + cắt trục trong ≥ 2.5 mm. Đặt motor vào thân, đầu to (phía lon) lún vào hốc thành, mặt hộp số áp vách. Xỏ 2 vít M3 × 29 từ mặt ngoài thành qua 2 lỗ motor, vặn tán phía trong (tán lỗ dưới nằm trong rãnh sàn).
3. Bánh sao cắm vào trục motor (lỗ D), vặn vít M2 × 8 từ mặt ngoài, ấn `nap_sao` che vít.
4. Trục bánh: xỏ trục thép Ø3 qua lỗ thân (Ø3.2, khít), lồng bánh tì/bánh dẫn hai bên (lỗ Ø3.5, quay nhẹ), ấn `nap_truc` vào 2 đầu trục (lỗ Ø3.1, ép chặt; keo 502 nếu lỏng), chừa rơ ~0.3.
5. Quàng xích (bánh dẫn cố định — không cần căng).
6. L298N 4 vít M2.5 × 6 lên trụ. Nắp thân 6 vít M3 × 8. Hộp pin trên nắp, tháp chụp lên (2 vít M3 × 10 từ dưới), ESP32-C3 trên khay nóc.

## Thông số kỹ thuật
- Dài ~180 (kể xích), rộng ~128 (kể núm), cao ~83. Thân rộng 60.2, thành 5.
- Motor TT (đo thật): dài 70, cao 22.5, mặt hộp số 18.8, đầu phía lon to hơn 1 mm/mặt (dài 28.5); trục ra 8; 2 lỗ M3 cách 17.5, cách trục 21. Trục ăn vào bánh sao ~7.5.
- Bánh sao z 31; bánh tì x 39 / 68.5 / 98, z 17.5; bánh dẫn x 128.57, z 35 (cố định).
- Vòng xích 36 mắt/bên; vị trí bánh dẫn tính cho bước 10.04 (khe chốt ~0.2/khớp → xích vừa căng, dư chùng tối đa ~5 mm cả vòng).
- Khe hở: bánh dẫn – thân 0.4 (moay-ơ) / 0.88 (mặt bích); bánh tì – vấu 0.3; núm – bánh 0.3.
- Lắp cả xe: lint không có va chạm giữa chi tiết in (chỉ khối giả motor/vít/trục).

## Tinh chỉnh
| Hiện tượng | Chỉnh |
|---|---|
| Trục thép không xỏ qua thân | Khoan lại lỗ bằng mũi 3.2; bản vá: lỗ Ø3.3 |
| `nap_truc` lỏng / quá chặt | Keo 502; bản vá: lỗ ±0.05 |
| Bánh quay nặng trên trục | Lỗ bánh Ø3.5 → Ø3.6 |
| Xích quá chùng / quá căng | Báo mức lệch → bản vá dời lỗ bánh dẫn (`gen_xich.py --buoc`) |
| Chốt lỏng trong tai ngoài | Keo 502; bản vá: lỗ tai ngoài Ø1.9 |
| Khớp xích rít | Lỗ tai giữa Ø2.2 → Ø2.3 |

## Giới hạn đã biết
- Chưa in thử. Lỗ L298N 37 × 37 và ESP32-C3 mini ≤ 35 × 26.5: giả định.
- Bánh dẫn cố định: nếu chốt/lỗ in lệch nhiều, xích có thể chùng/căng — phải in lại thân (hoặc thêm/bớt mắt).
- Chưa có camera (ESP32-C3 không đọc OV2640) — bản sau: ESP32-CAM + đầu xoay 2 servo.

## Ảnh
01 lắp 4 góc · 02 iso · 03 nhìn ngang · 04 mặt cắt ngang tâm trục motor (hốc đầu to, vít M3 × 29) · 05 mặt cắt trục thép bánh tì · 06 núm bánh sao · 07 núm trục · 08 các chi tiết theo hướng in · 09 tách rời đánh số.
