# xe-tang-trinh-sat — xe tăng trinh sát (xích, có camera)

Xe tăng xích dài khoảng 18 cm, leo được địa hình. Gồm 2 motor TT vàng 1:48, mạch ESP32-CAM (camera nhìn thẳng phía trước), mạch L298N và pin 2 × 18650. Các mạch nối bằng dây dupont, không cần hàn.

**Phiên bản hiện hành:** [v2.1.0](releases/v2.1.0/) (có giảm xóc, nắp pin trượt) và [v1.3.0](releases/v1.3.0/) (không giảm xóc), 2026-12-13. Chưa in thử nguyên bộ.

Đầy đủ BOM, vít, cách in, lắp ráp: xem README trong từng thư mục phát hành.

- **Firmware:** [devmindtan/xe-tang-robot-firmware](https://github.com/devmindtan/xe-tang-robot-firmware) — máy này: `~/Documents/code/xe-tang-robot-firmware`
- Tên cũ: `xe-tang-robot` (đổi 2026-12-12; tag `xe-tang-robot/v1.0.0..v1.2.0` vẫn giữ), trước nữa `banh-xich-robot`.
- Bản kế tiếp có vũ khí: [`xe-tang-tan-cong`](../xe-tang-tan-cong/).

## Tóm tắt

| Hạng mục | Thông tin |
|---|---|
| Kích thước | dài ~205 (cả đuôi), rộng ~143, cao ~101 mm |
| Chi tiết in | 18 loại (v1.3.0), 22 loại (v2.1.0: + 2 tay đòn + 2 chụp cần) |
| Vít | M3: motor 4 × 25, nắp 4 × 12 + 2 × 16, tháp 25 + 20, khóa nắp đầu 25, L298N 4, bánh sao 2 × 8 (+6 × 6 ở v2.0.0) |
| Trục | v1.3.0: 4 × Ø3 × 141.5 + 1 × 70; v2.0.0: 1 × 141.5 + 6 × 40.4 + 1 × 70 |
| Camera | ESP32-CAM trong đầu tháp, đầu tháp là nắp bản lề |
| Pin | Nắp pin bản lề, lật ra lấy pin sạc không cần tháo vít |

## Phiên bản

| Bản | Ngày | Nội dung chính |
|---|---|---|
| v2.1.0 | 2026-12-13 | Nắp pin trượt, ESP sát vách + ống che sáng, cần tay đòn thép Ø2 |
| v2.0.0 | 2026-12-13 | Như v1.3.0 + giảm xóc lò xo 6 bánh tì |
| v1.3.0 | 2026-12-13 | Tháp mới (nắp đầu bản lề, khoang rộng), giữ ESP chắc, đuôi chống lật, hộp tải mũi; bánh tì cứng |
| v1.2.0 | 2026-12-12 | ESP32-CAM, nắp pin bản lề, công tắc, khớp nối trục vít M3, núm nón ôm trục sâu, mái mũi tách rời |
| v1.1.0 | 2026-12-11 | Motor đo thật, 4 trục thép xuyên thân, bánh dẫn cố định, ESP32-C3 |
| v1.0.0 | — | Bản đầu (tên `banh-xich-robot`) |

Chi tiết từng lần sửa: [`CHANGELOG.md`](CHANGELOG.md).

## Thư mục

- `src/` — nguồn đang làm.
- `work/in/` — file in nháp.
- `releases/` — các bản đã phát hành (không sửa).
