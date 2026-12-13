# xe-tang-robot v1.2.0 — xe tăng xích robot có camera (ESP32-CAM)

Phát hành 2026-12-12. Đây là bản gộp các sửa đổi sau lần in thử v1.1.0.

Xe tăng xích nhỏ, dài khoảng 18 cm. Gồm 2 motor TT vàng 1:48, mạch **ESP32-CAM** (camera nhìn thẳng phía trước), mạch L298N và pin 2 × 18650. Các mạch nối bằng dây dupont, không cần hàn.

> **Không lắp lẫn với v1.1.0.** Thân, nắp, tháp, bánh sao và núm đều đổi kích thước. Trục thép cũng dài hơn (130.5).

## Điểm mới so với v1.1.0

| Nhóm | Thay đổi |
|---|---|
| Motor | Lùi chỗ đặt motor 0.8 mm cho trục motor nằm đúng tâm lỗ bánh. Bỏ khối chặn giữa 2 motor. |
| Bánh sao | **Khớp nối trục** (`truc_noi`) dán cứng lên trục motor. Bánh sao giữ bằng vít M3 × 8. Bước răng chỉnh theo xích đo thật (10 mắt = 100 mm), ăn xích đều cả vòng. |
| Camera | **ESP32-CAM dựng đứng trong tháp.** Vách trước kín, chỉ khoét lỗ cho camera (10 × 10) và đèn flash (4.5 × 4.5). |
| Pin | **Nắp pin có bản lề**, chốt bằng đoạn filament. Lật nắp lấy pin ra sạc, không cần tháo vít. |
| Công tắc | Công tắc nguồn vuông 12 mm gắn chìm sau vách đuôi tháp, chỉ lộ nút đỏ ra ngoài. |
| Đi dây | Thêm lỗ luồn dây trên nắp thân (sau mạch cam, cạnh trụ đuôi). |
| Núm | Núm trục và núm bánh sao làm dạng nón lục giác to hơn. Núm trục ôm sâu 6 mm vào trục thép. |
| In ấn | Tách **tấm mái xiên trên mũi** (`nap_mui`) ra in riêng rồi dán, để thân in không cần support. |
| Vít | Cả xe chỉ dùng **vít M3** (bỏ hết vít M2 / M2.5). |

## Chi tiết in

| # | Chi tiết | File | Số lượng |
|---|---|---|---|
| 1 | Mắt xích (bước 10, rộng 20, có gai bám) | `mat_xich` | 72 (+4 dự phòng) |
| 2 | Bánh sao 10 răng (bánh kéo, gắn motor) | `banh_sao` | 2 |
| 3 | Bánh dẫn phía trước (cố định) | `banh_dan` | 2 |
| 4 | Bánh tì dưới gầm | `banh_do` | 6 |
| 5 | Thân xe | `khung` | 1 |
| 6 | Nắp thân | `mat_tren` | 1 |
| 7 | Tháp: hộp pin + buồng ESP32-CAM + chỗ gắn công tắc | `thap` | 1 |
| 8 | Núm giữ đầu trục thép | `nap_truc` | 8 |
| 9 | Núm che vít bánh sao | `nap_sao` | 2 |
| 10 | Nắp pin có bản lề | `nap_pin` | 1 |
| 11 | Khớp nối trục motor | `truc_noi` | 2 |
| 12 | Tấm mái xiên trên mũi (dán vào thân) | `nap_mui` | 1 |

Số thứ tự khớp với ảnh `images/14_tach_roi.png`.

**File:**
- File in (đã xoay sẵn hướng in): `print/stl/`, `print/3mf/`.
- CAD: `cad/<chi_tiet>.step` cho từng chi tiết; cả xe lắp sẵn là `cad/xe_tang_robot_lap_rap.step`, `.glb`, `.obj`.
- Nguồn: `source/banh_xich.forma` (các chi tiết), `source/lap_rap.forma` (cảnh lắp ráp), `source/gen_xich.py` (tính vòng xích).

## Vật tư cần mua

**Vít M3:**

| Vít | SL | Dùng ở đâu |
|---|---|---|
| M3 × 29 + tán M3 | 4 + 4 | Giữ motor vào thành thân |
| M3 × 8 | 6 | Nắp thân vào thân |
| M3 × 25 + tán M3 | 2 + 2 | Tháp vào nắp thân (tán nằm trong hốc dưới nắp) |
| M3 × 6–8 | 4 | Mạch L298N lên trụ (vít tự ăn ren vào lỗ Ø2.7) |
| M3 × 8 | 2 | Bánh sao vào khớp nối trục (vít tự ăn ren vào lỗ Ø2.7) |

Tổng cộng 18 vít và 6 tán.

**Khác:**
- 4 **trục thép tròn Ø3 dài 130.5 mm**.
- Filament 1.75:
  - 72 đoạn dài 20 mm làm chốt xích.
  - 1 đoạn dài 47 mm làm chốt bản lề nắp pin.
- Keo 502 hoặc epoxy để dán khớp nối trục và tấm mái mũi.
- Điện tử:
  - 2 motor TT vàng 1:48 hai trục.
  - ESP32-CAM (AI Thinker).
  - Mạch L298N.
  - Hộp pin 2 × 18650.
  - Công tắc vuông 12 × 12 × 6.5, nút Ø5.5.
  - Mạch sạc TP4056.
  - Dây dupont.

## In

- **Vật liệu:** PETG (nên dùng cho xích) hoặc PLA. Lớp 0.2, 3–4 vách, infill 30–40 %.
- **Hướng in** (file đã xoay sẵn, xem ảnh `images/13_huong_in.png`):
  - Thân in đứng, đáy xuống bàn, không cần support vì mái mũi đã tách riêng.
  - Nắp thân và nắp pin in úp.
  - Tháp in nằm nghiêng.
  - Tấm mái mũi in mặt ngoài úp xuống bàn.
  - Núm in chân xuống, chóp lên.
  - Khớp nối trục in đầu vít xuống.
- **Nên in thử trước:**
  - 3–4 mắt xích để thử chốt filament.
  - 1 núm trục để thử độ ép lên trục Ø3.
  - 1 khớp nối trục để thử độ vừa trục motor.

## Lắp ráp

1. **Xích:** cắt 72 đoạn filament dài 20 mm. Lồng mắt này vào mắt kia, xỏ chốt, hơ cho bè 2 đầu. Mỗi bên 36 mắt.
2. **Motor:** cắt các vấu thừa trên hộp số và cắt bớt trục phía trong ít nhất 2.5 mm. Đặt motor vào thân, xỏ vít M3 × 29 từ mặt ngoài thành, vặn tán ở phía trong.
3. **Khớp nối trục:** bôi keo 502 hoặc epoxy, ấn khớp nối vào trục D của motor, chờ keo khô.
4. **Bánh sao:** lồng bánh sao vào khớp nối. Vặn vít M3 × 8 từ mặt ngoài, rồi ấn `nap_sao` che đầu vít.
5. **Bánh tì và bánh dẫn:**
   - Xỏ trục thép Ø3 dài 130.5 qua lỗ thân.
   - Lồng bánh vào hai bên.
   - Ấn `nap_truc` vào 2 đầu trục, mỗi đầu ăn vào 6 mm. Chừa khe khoảng 0.3 mm để bánh quay tự do.
6. **Tấm mái mũi:** dán `nap_mui` lên mũi thân bằng keo 502 hoặc epoxy.
7. **Mạch L298N:** bắt 4 vít M3 lên trụ. Đi dây motor.
8. **Nắp thân:** đặt 2 tán M3 vào hốc lục giác dưới nắp, rồi bắt nắp vào thân bằng 6 vít M3 × 8.
9. **Tháp:**
   - Cài ESP32-CAM đứng vào 2 rãnh trong tháp, camera và flash quay ra 2 lỗ phía trước.
   - Dán công tắc vào sau vách đuôi.
   - Đặt hộp pin, chụp tháp lên nắp thân, vặn 2 vít M3 × 25 từ trên nóc xuống.
10. **Nắp pin:** đặt nắp vào bản lề, xỏ đoạn filament 47 mm làm chốt.

## Sử dụng

- **Sạc pin:** lật nắp pin ra sau, lấy pin ra sạc bằng TP4056, không cần tháo vít.
- **Bật/tắt:** bấm nút đỏ ở đuôi tháp.
- **Nạp firmware:** xem repo `xe-tang-robot-firmware`.

## Thông số kỹ thuật

- **Kích thước:** dài ~180 (kể cả xích), rộng ~136 (kể cả núm), cao ~94.
- **Thân:** rộng 60.2, thành dày 5.
- **Bánh:**
  - Bánh sao: 10 răng, bước 10.05 (đo thật: 10 mắt xích = 100 mm).
  - Bánh dẫn cố định.
  - Mỗi bên 36 mắt xích.
- **Khớp nối trục:** lỗ D 5.7 × 4.0, sâu 7.5. Mặt ngoài có 2 mặt phẳng để cài vào bánh sao.
- **Tháp:**
  - Phần pin cao 23.
  - Phần camera cao 44.
  - Lỗ camera 10 × 10: cách mép trái mạch 10, mép trên lỗ cách đỉnh mạch 5.
  - Lỗ flash 4.5 × 4.5: sát mép phải mạch, cách đáy mạch 9.
- **Núm trục:** dạng nón lục giác, chân rộng 11.2, cao 8.6. Lỗ ôm trục Ø2.95, sâu 6.3 (ép chặt).
- **Kiểm tra va chạm:** các chi tiết in không va chạm nhau. Chỉ trục thép lồng chặt vào núm (đúng thiết kế ép).

## Bảng tinh chỉnh

| Hiện tượng | Cách chỉnh |
|---|---|
| Núm trục quá chặt, ấn không vào | Khoan lại lỗ bằng mũi 3.0 |
| Núm trục lỏng | Thêm keo 502 |
| Khớp nối trục không vào trục motor | Báo số đo để nới lỗ D thêm 0.05 |
| Bánh sao không ăn xích đều | Báo số nấc khớp để chỉnh bước răng |
| Vít M3 vào lỗ Ø2.7 quá cứng | Khoan lại lỗ bằng mũi 2.8 |
| Trục thép không xỏ qua thân | Khoan lại lỗ bằng mũi 3.2 |
| Chốt bản lề nắp pin lỏng | Dùng đoạn filament hơ bè 1 đầu |

## Giới hạn đã biết

- Bản này chưa in thử nguyên bộ. Các phần mới (khớp nối, tháp camera, nắp pin) chưa được kiểm chứng bằng in thật.
- Mặt dưới mũi thân dốc 29°, một số máy in có thể cần support nhẹ ở đó.
- Camera cố định, không xoay được.

## Ảnh

| Ảnh | Nội dung |
|---|---|
| 01 | Xe lắp ráp, nhìn 4 góc |
| 02 | Xe lắp ráp, góc iso |
| 03 | Xe lắp ráp, nhìn ngang |
| 04 | Motor đã lùi về sau 0.8 mm |
| 05 | Mặt cắt buồng ESP32-CAM |
| 06 | Mặt trước tháp, lỗ camera và flash |
| 07 | Nắp pin đang mở |
| 08 | Bản lề nắp pin |
| 09 | Công tắc nguồn ở đuôi tháp |
| 10 | Mặt cắt bánh sao, khớp nối trục và núm |
| 11 | Tấm mái mũi tách rời |
| 12 | Núm trục ôm trục thép |
| 13 | Các chi tiết theo hướng in |
| 14 | Các chi tiết tách rời, có đánh số |
