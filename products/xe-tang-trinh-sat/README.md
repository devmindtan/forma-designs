# xe-tang-trinh-sat — xe tăng trinh sát (xích, có camera)

Xe tăng xích dài khoảng 18 cm, leo được địa hình. Gồm 2 motor TT vàng 1:48, mạch ESP32-CAM (camera nhìn thẳng phía trước), mạch L298N và pin 2 × 18650. Các mạch nối bằng dây dupont, không cần hàn.

**Phiên bản hiện hành:** [v1.2.0](releases/v1.2.0/) (2026-12-12). Chưa in thử nguyên bộ.

Đầy đủ BOM, vít, cách in, lắp ráp và bảng tinh chỉnh: xem [`releases/v1.2.0/README.md`](releases/v1.2.0/README.md).

- Firmware: `~/Documents/code/xe-tang-robot-firmware`.
- Tên cũ: `xe-tang-robot` (đổi 2026-12-12; tag `xe-tang-robot/v1.0.0..v1.2.0` vẫn giữ), trước nữa `banh-xich-robot`.
- Bản kế tiếp có vũ khí: [`xe-tang-tan-cong`](../xe-tang-tan-cong/).

## Tóm tắt

| Hạng mục | Thông tin |
|---|---|
| Kích thước | dài ~180, rộng ~136, cao ~94 mm |
| Chi tiết in | 12 loại: xích, 3 loại bánh, thân, nắp thân, tháp, nắp pin, mái mũi, khớp nối trục, 2 loại núm |
| Vít | 18 vít M3 + 6 tán M3; không còn M2/M2.5 |
| Trục | 4 trục thép Ø3 dài 130.5 |
| Camera | ESP32-CAM dựng đứng trong tháp, cố định |
| Pin | Nắp pin bản lề, lật ra lấy pin sạc không cần tháo vít |

## Phiên bản

| Bản | Ngày | Nội dung chính |
|---|---|---|
| v1.2.0 | 2026-12-12 | ESP32-CAM, nắp pin bản lề, công tắc, khớp nối trục vít M3, núm nón ôm trục sâu, mái mũi tách rời |
| v1.1.0 | 2026-12-11 | Motor đo thật, 4 trục thép xuyên thân, bánh dẫn cố định, ESP32-C3 |
| v1.0.0 | — | Bản đầu (tên `banh-xich-robot`) |

Chi tiết từng lần sửa: [`CHANGELOG.md`](CHANGELOG.md).

## Thư mục

- `src/` — nguồn đang làm.
- `work/in/` — file in nháp.
- `releases/` — các bản đã phát hành (không sửa).
