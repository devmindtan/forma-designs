# Hộp pin 2 × 18650 nối tiếp (hop-pin-18650-2s)

Hộp pin tự in cho **2 cell 18650 nối tiếp (2S, 7.4 V, đầy 8.4 V)**, vừa khoang hộp pin của [xe-tang-trinh-sat](../xe-tang-trinh-sat/) (77 × 41 × 20).

- **Phiên bản hiện hành:** _(chưa phát hành)_
- **Trạng thái:** nháp (nhánh `hop-pin-18650-2s/nhap`)
- **Mã nguồn:** [src/hop_pin_18650_2s.forma](src/hop_pin_18650_2s.forma)

## Tham khảo đã xem (2026-12-14)
- [MakerWorld 844159 — 18650 case 2S/3S](https://www.makerworld.com/en/models/844159): cửa sổ đáy để đẩy pin ra (không dùng: hộp nằm trong khoang xe, đáy bị che → dùng ruy băng).
- [MakerWorld 1374728 — holder 2.0](https://www.makerworld.com/en/models/1374728): lá lò xo 10 / 12–13 / 18.5 mm.
- [Thingiverse 2S qua STLFinder](https://stlfinder.com/model/18650-battery-holder-2s-K88R6i83/3137454): dùng lá tiếp điểm AA, khuyên PETG, 4 viền.
- [Printables 671264](https://www.printables.com/model/671264-18650-battery-holdersled-x1234): dòng lớn làm lò xo cực − nóng.
- [Printables 541519 — Ultimate Parametric Battery Box](https://www.printables.com/model/541519-the-ultimate-parametric-battery-box): vát mép khe, khe hở tham số.

## Vật tư
| Thứ | SL | Ghi chú |
|---|---|---|
| Hộp in `vo` | 1 | 77 × 41 × 19.7, in đứng, không support |
| Pin 18650 **đầu bằng/núm, không mạch bảo vệ** (dài 65) | 2 | pin có mạch bảo vệ dài 68–69 → **không vừa** |
| Lá tiếp điểm pin 18650 (bản + và bản lò xo −) | 2 bộ | **GIẢ ĐỊNH** 14 × 16 × 0.3; cắm vào khe 0.9 × 15 |
| Dây 22 AWG đỏ/đen | ~20 cm | |

## Lấy pin ra / lắp vào
- **Khuyết lõm giữa hộp** (2 thành bên + vách giữa hạ xuống ngang tâm pin): 2 ngón tay kẹp thân pin nhấc ra.
- **Dây vải/ruy băng** (rộng ≤ 10) luồn qua 2 khe dưới đáy mỗi máng, vòng dưới pin → kéo 2 đầu là pin bật lên.
- **Lắp:** tì đầu − vào lò xo, nén nhẹ rồi hạ đầu + xuống.

## Nối dây
![Sơ đồ nối tiếp](docs/so_do_noi_tiep.png) (nguồn: `docs/so_do_noi_tiep.svg`)

```
  đầu −x (cầu nối)                         đầu +x (2 dây ra)
  [A: lò xo −]──┐                    ┌──[A: bản +] ───── dây ĐỎ (+7.4 V)
                │ dây ngắn trong rãnh │
  [B: bản +] ───┘                    └──[B: lò xo −] ─── dây ĐEN (−)
```
Pin A: cực + về phía +x. Pin B: cực + về phía −x (lắp ngược chiều nhau). Hàn dây vào chân lá tiếp điểm **trước** khi cắm lá vào khe.

## Đấu vào xe tăng
```
dây ĐỎ ── công tắc ── L298N "12V" ─┬─ (jumper 5V GẮN) ── L298N "5V" ── ESP32-CAM 5V
dây ĐEN ─────────────── L298N GND ─┴──────────────────────────────── ESP32-CAM GND
```
- L298N nhận 7–8.4 V tốt; giữ jumper 5V để mạch ổn áp trên L298N cấp 5 V cho ESP32-CAM.
- **Sạc:** lấy từng cell ra sạc bằng TP4056 như cũ. Muốn sạc ngay trong hộp phải thêm mạch bảo vệ **BMS 2S** + sạc 8.4 V.
- **Không** để hai cell lệch áp quá 0.1 V khi lắp (sạc đầy cả hai trước).
