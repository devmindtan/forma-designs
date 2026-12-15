# da-penalty — trò chơi đá penalty để bàn

**Trạng thái:** nháp đầu (nhánh `da-penalty/thiet-ke`), chưa phát hành.

- **Firmware:** `~/Documents/code/da-penalty-firmware` (repo riêng, chưa tạo — không viết trong repo này)

Hai người chơi:
- **Người đá:** đặt bi ve Ø16 vào lỗ trên nắp che, đẩy núm sang trái / giữa / phải (3 nấc, ±13°), kéo núm lùi ~10 mm rồi thả. Nắp che giấu hướng mâm sút với thủ môn.
- **Thủ môn:** ngồi sau hộp điện, gạt joystick trái/phải — servo nằm **dưới** khung thành, thủ môn xoay quanh trục ở **chân**, đổ người ±70° chặn góc trái, giữa, phải.

## Chi tiết

| # | Chi tiết | Tên | SL | Hướng in |
|---|---|---|---|---|
| 1 | Sân tấm 1 (phía người đá) 95 × 120 × 2.4 | `san_1` | 1 | đáy xuống |
| 2 | Sân tấm 2 90 × 120 × 2.4 | `san_2` | 1 | đáy xuống |
| 3 | Đế khung thành + hộp điện + giá servo | `de_thanh` | 1 | đáy xuống |
| 4 | Nắp che mâm sút | `nap_che` | 1 | đứng (nóc bắc cầu) |
| 5 | Xà ngang + mái | `mai_thanh` | 1 | phẳng |
| 6 | Nắp hộp điện (lỗ joystick) | `nap_hop` | 1 | mặt trên xuống |
| 7 | Mâm sút | `mam_sut` | 1 | đáy xuống |
| 8 | Cần sút + núm | `can_sut` | 1 | đứng, núm xuống |
| 9 | Đầu sút (dán vào đầu cần) | `dau_sut` | 1 | mặt phẳng xuống |
| 10 | Thủ môn | `thu_mon` | 1 | nằm, mặt trước xuống |

Ghép: tấm 1 → tấm 2 → đế khung thành bằng đuôi én thả từ trên xuống. Mọi chi tiết ≤ 138 mm, vừa bàn Ender-3 V3 SE (220).

## Mua (GIẢ ĐỊNH — chưa đo thật)
Servo SG90, joystick KY-023, Arduino Nano, bi ve Ø16, lò xo nén (trong ≥5.4, ngoài ≤9, dài ~25, dây 0.6), vít M3×8 (~13), vít M2 kèm servo.

## Mạch (giao tiếp cho firmware)
| Linh kiện | Chân | Nano |
|---|---|---|
| Servo SG90 | tín hiệu (cam) | D9 |
| Servo SG90 | + / − | 5V / GND |
| Joystick KY-023 | VRx (trái/phải) | A0 |
| Joystick KY-023 | VRy | A1 (không dùng) |
| Joystick KY-023 | SW | D2 |
| Joystick KY-023 | +5V / GND | 5V / GND |

Nguồn: cáp USB vào Nano (cửa sổ bên hông hộp điện). Gợi ý cho firmware: 3 vị trí servo (−70°, 0, +70° quanh tâm 90°) theo VRx.
