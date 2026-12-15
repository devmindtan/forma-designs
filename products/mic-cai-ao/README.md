# Mic cài áo không dây (mic-cai-ao)

Mic cài áo không dây dáng **mic mini**: thân trụ Ø36 mở 2 nửa + đầu mic tròn lưới Ø38, cao ~92: **ghi âm** truyền qua Wi-Fi sang điện thoại/máy tính (không thẻ nhớ) và **gọi điện** (điện thoại nhận như tai nghe Bluetooth).

- **Phiên bản hiện hành:** _(chưa phát hành)_
- **Trạng thái:** nháp (nhánh `mic-cai-ao/nhap`)
- **Mã nguồn đang làm:** [src/mic_cai_ao.forma](src/mic_cai_ao.forma) — bản có dây cũ: `archive/v0.1_co-day-electret.forma`
- **Firmware:** repo riêng `~/Documents/code/mic-cai-ao-firmware` (do session firmware phụ trách; chưa tạo)

## Chi tiết
| # | Chi tiết | SL | Nguồn |
|---|---|---|---|
| 1 | `than_truoc` — nửa trước: ray ESP32, lỗ nút, thanh đỡ nút | 1 | in |
| 1b | `than_sau` — nửa sau: kệ pin, rãnh mạch sạc, USB-C ở đáy, lỗ chốt kẹp | 1 | in |
| 1c | `vong_day` — vòng ôm đáy | 1 | in |
| 2 | `nap` — nắp trên, 2 vấu giữ INMP441, 4 ngón lẫy khóa đầu mic | 1 | in |
| 3 | `dau_mic` — đầu mic tròn lưới lỗ | 1 | in úp |
| 4 | `chup` — chụp nút | 1 | in |
| 5 | `kep` — kẹp áo sau lưng, 2 chốt cắm + keo | 1 | in |
| — | ESP32 D1 Mini (WROOM-32, **không dùng S3** — S3 không có Bluetooth Classic để gọi), mic I2S INMP441, LiPo **602030** (chốt), vít M2×20 ×2, sạc TP4056 USB-C, nút 6 × 6 — tất cả **GIẢ ĐỊNH** kích thước | | mua |

## Mạch (giao tiếp cho firmware)
INMP441: SCK GPIO26, WS GPIO25, SD GPIO33, L/R → GND. Nút GPIO27 → GND.
LiPo → TP4056 (B+/B−) → OUT+ → chân 3V3 qua LDO của D1 Mini (5V pin). Chức năng nút: bấm = bắt đầu/dừng ghi; giữ 2 s = nghe/ngắt cuộc gọi.

**Yêu cầu cho firmware:** ghi âm = stream 48 kHz/16-bit mono qua Wi-Fi (mic tự phát Wi-Fi hoặc vào Wi-Fi nhà), bên nhận mở trình duyệt để nghe/ghi thành file; gọi điện = Bluetooth Classic HFP. Không có thẻ nhớ → sóng chập chờn sẽ mất đoạn đó (nên có bộ đệm vài giây trong RAM).

## Việc tiếp theo
- [ ] Đo linh kiện thật → chỉnh hộp
- [ ] Repo firmware riêng (session khác)
