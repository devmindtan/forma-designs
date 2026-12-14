# Cân tiểu li 500 g / 0.1 g (can-tieu-li)

Cân điện tử để bàn: loadcell thanh 500 g + HX711 + Arduino Nano + OLED 0.96", nút TARE, cấp nguồn qua cáp USB.

- **Phiên bản hiện hành:** _(chưa phát hành)_
- **Trạng thái:** nháp (nhánh `can-tieu-li/nhap`)
- **Mã nguồn đang làm:** [src/can_tieu_li.forma](src/can_tieu_li.forma)
- **Lịch sử:** [CHANGELOG.md](CHANGELOG.md)
- **Firmware:** [firmware/can_tieu_li/can_tieu_li.ino](firmware/can_tieu_li/can_tieu_li.ino) (Arduino IDE, board Arduino Nano)

## Chi tiết
| # | Chi tiết | SL | Nguồn |
|---|---|---|---|
| 1 | `vo` — vỏ 160 × 110 × 32, cửa sổ OLED, lỗ nút, lỗ USB trái | 1 | in |
| 2 | `de` — tấm đáy + bệ loadcell, chân đỡ Nano/HX711, trụ nút | 1 | in |
| 3 | `dia` — đĩa cân Ø90 liền trụ đỡ (xuyên lỗ nắp) | 1 | in |
| 4 | `nut` — chụp nút TARE | 1 | in |
| — | Loadcell 500 g 80 × 12.7 × 12.7 (**GIẢ ĐỊNH**), HX711, Arduino Nano, OLED 0.96" I2C, nút 12 × 12, 4 vít M4 × 16, 4 vít M3 × 8 tự ren | | mua |

## Cơ cấu
Loadcell **công-xôn**: đầu trái vít xuống bệ trên đáy, đầu phải mang đĩa. Đĩa cách mặt vỏ 1 mm → **chặn quá tải**
(đè mạnh thì đĩa tì xuống vỏ trước khi loadcell cong quá). Trụ đỡ đĩa cách mép lỗ nắp ≥ 3 mm → không ma sát.

## Mạch
Loadcell (đỏ E+, đen E−, trắng A−, xanh A+) → HX711 → Nano D2 (DT) / D3 (SCK); OLED SDA A4, SCL A5; nút TARE D4 → GND.
Thư viện: `HX711` (bogde), `Adafruit SSD1306`, `Adafruit GFX`. **Hiệu chuẩn:** giữ nút TARE khi cắm điện → làm theo màn hình (bỏ trống → bấm → đặt quả cân 100 g → bấm); hệ số lưu EEPROM.

## Firmware
`firmware/can_tieu_li/can_tieu_li.ino` — đọc HX711, trung bình + lọc, hiện 0.1 g, bấm TARE về 0, báo QUÁ TẢI > 520 g. Mở bằng Arduino IDE, board *Arduino Nano* (bản clone CH340: chọn *ATmega328P (Old Bootloader)*).

## Việc tiếp theo
- [ ] Đo loadcell thật (dài, lỗ vít, khoảng cách lỗ) và OLED (lỗ bắt vít) → chỉnh bệ, trụ đỡ
- [ ] Nạp firmware, hiệu chuẩn, kiểm độ trôi sau 10 phút
