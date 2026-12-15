# Tủ ngăn kéo module (hop-tang-module)

Tủ đựng ốc vít và mạch ghép từ **nhiều ô nhỏ in riêng**, mỗi ô có **ngăn kéo**. Ghép **lên trên và sang ngang không giới hạn** bằng đuôi én trượt từ mặt trước.

- **Phiên bản hiện hành:** _(chưa phát hành)_
- **Trạng thái:** nháp 2 (nhánh `hop-tang-module/nhap`); bản tầng chồng 105 mm cũ: `archive/v0.1_tang-chong-105.forma`
- **Mã nguồn:** [src/gen_hop_ngan_keo.py](src/gen_hop_ngan_keo.py) → sinh [src/hop_ngan_keo.forma](src/hop_ngan_keo.forma) (sửa file .py) · cảnh lắp `work/lap.forma`

## Chi tiết (số khớp `work/tach_roi.png`)
| # | Chi tiết | Kích thước (rộng × cao × sâu) | Dùng cho |
|---|---|---|---|
| 1 | `vo_1x1` — vỏ ô đơn | 60 × 30 × 90 | ốc, vít, linh kiện nhỏ |
| 2 | `nk_1x1` — ngăn kéo ô đơn | lòng 51 × 23 × 85 | |
| 3 | `vo_1x2` — vỏ ô cao | 60 × 60 × 90 | mạch, module |
| 4 | `nk_1x2` — ngăn kéo ô cao | lòng 51 × 53 × 85 | |

## Ghép
- Lưới ô 60 × 30. Mỗi vỏ có **lưỡi đuôi én ở mặt trên + mặt phải**, **rãnh ở mặt dưới + mặt trái** (khe 0.3/phía, trượt nhẹ tay; đầu lưỡi ở mặt sau ngắn 0.8 và miệng rãnh mặt sau loe 1 mm để lớp đầu phình không làm kẹt).
- Ghép: đặt vỏ mới thẳng hàng, **trượt từ trước ra sau** cho lưỡi vào rãnh. Ô cao (1×2) có 2 lưỡi bên → khớp với 2 ô đơn cạnh nó.
- Thêm cỡ ô khác (vd 2×1 rộng 120 cho mạch to): đổi `unit(...)` trong file .py, vẫn khớp lưới.

## In
PLA, lớp 0.2. **Vỏ đứng trên mặt sau** (đuôi én thẳng đứng → không support, cao 90). **Ngăn kéo đứng trên mặt trước.**
Mặt trước ngăn kéo: lỗ móc tay Ø18 ở mép trên, khe nhãn 26 × 0.6.

## Việc tiếp theo
- [ ] In thử 2 ô đơn: kiểm đuôi én 0.3 (lỏng quá → 0.25, vẫn chặt → 0.35), ngăn kéo trơn
- [ ] Gờ chặn ngăn kéo không rơi ra (nếu cần)
- [ ] Nắp bịt lưỡi/rãnh lộ ở mép ngoài (tuỳ chọn)
