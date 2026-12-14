# Hộp tầng module (hop-tang-module)

Hộp đựng ốc vít và mạch điện tử **xếp chồng nhiều tầng** và **ghép ngang không giới hạn** — mỗi chi tiết vừa bàn in 220 × 220.

- **Phiên bản hiện hành:** _(chưa phát hành)_
- **Trạng thái:** nháp (nhánh `hop-tang-module/nhap`)
- **Mã nguồn đang làm:** [src/hop_tang_module.forma](src/hop_tang_module.forma) · cảnh lắp `work/lap.forma`

## Chi tiết (số khớp `work/tach_roi.png`)
| # | Chi tiết | Kích thước | Ghi chú |
|---|---|---|---|
| 1 | `de` — đế | 105 × 105 × 6 | 2 lưỡi đuôi én +x/+y, 2 rãnh −x/−y → ghép đế thành lưới 1×2, 2×2, 3×3… |
| 2 | `tang_oc` — tầng ốc | 105 × 105 × 28 | 16 ô 25 × 25 cố định |
| 3 | `tang_mach` — tầng mạch | 105 × 105 × 48 | trống, rãnh cắm vách mỗi 20 mm |
| 4 | `nap` — nắp | 105 × 105 × 5.4 | vấu nạy phía trước |
| 5 | `vach` — vách rời | 101 × 39 × 1.4 | cắm/rút để chia ngăn tầng mạch |

## Mở rộng
- **Lên cao:** đáy mỗi tầng có váy cắm sâu 3 mm vào miệng tầng dưới (khe 0.25) → chồng bao nhiêu tầng cũng được, thứ tự tuỳ ý.
- **Sang ngang:** đế ghép đuôi én (khe 0.2) — trượt đế mới vào từ trên xuống.
- **Thêm loại tầng mới:** chỉ cần giữ ô 105 × 105, váy 101.3 cao 3, miệng trong 101.8.

## In
PLA, lớp 0.2, 2–3 viền. Đế/tầng: đáy xuống bàn; nắp: úp mặt xuống; vách: nằm. Không cần support.
Mỗi tầng có khe nhãn 40 × 0.8 ở mặt trước để cài/dán nhãn.
