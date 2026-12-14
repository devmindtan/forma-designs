# Mic cài áo không dây (mic-cai-ao)

Hộp mic kẹp áo không dây bo tròn 54 × 46 × 21 (góc R12, mặt trước vòm): **ghi âm** truyền qua Wi-Fi sang điện thoại/máy tính (không thẻ nhớ) và **gọi điện** (điện thoại nhận như tai nghe Bluetooth).

- **Phiên bản hiện hành:** _(chưa phát hành)_
- **Trạng thái:** nháp (nhánh `mic-cai-ao/nhap`)
- **Mã nguồn đang làm:** [src/mic_cai_ao.forma](src/mic_cai_ao.forma) — bản có dây cũ: `archive/v0.1_co-day-electret.forma`
- **Firmware:** repo riêng `~/Documents/code/mic-cai-ao-firmware` (do session firmware phụ trách; chưa tạo)

## Chi tiết
| # | Chi tiết | SL | Nguồn |
|---|---|---|---|
| 1 | `than` — hộp, lỗ USB-C sạc ở thành trái | 1 | in |
| 2 | `nap` — mặt trước: lỗ mic + ống dẫn âm tới INMP441, lỗ nút | 1 | in |
| 3 | `chup` — chụp nút | 1 | in |
| 4 | `kep` — kẹp áo sau lưng, 2 chốt cắm + keo | 1 | in |
| — | ESP32 D1 Mini (WROOM-32, **không dùng S3** — S3 không có Bluetooth Classic để gọi), mic I2S INMP441, LiPo 502030 250 mAh, sạc TP4056 USB-C, nút 6 × 6 — tất cả **GIẢ ĐỊNH** kích thước | | mua |

## Mạch (giao tiếp cho firmware)
INMP441: SCK GPIO26, WS GPIO25, SD GPIO33, L/R → GND. Nút GPIO27 → GND.
LiPo → TP4056 (B+/B−) → OUT+ → chân 3V3 qua LDO của D1 Mini (5V pin). Chức năng nút: bấm = bắt đầu/dừng ghi; giữ 2 s = nghe/ngắt cuộc gọi.

**Yêu cầu cho firmware:** ghi âm = stream 48 kHz/16-bit mono qua Wi-Fi (mic tự phát Wi-Fi hoặc vào Wi-Fi nhà), bên nhận mở trình duyệt để nghe/ghi thành file; gọi điện = Bluetooth Classic HFP. Không có thẻ nhớ → sóng chập chờn sẽ mất đoạn đó (nên có bộ đệm vài giây trong RAM).

## Việc tiếp theo
- [ ] Đo linh kiện thật → chỉnh hộp
- [ ] Repo firmware riêng (session khác)
