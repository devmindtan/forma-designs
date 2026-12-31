# Tháp hộp xoay (thap-xoay)

Hộp để bàn dạng tháp Maya 9 bậc: xoay tầng trên, bốn hộp bên dưới xòe ra. 9 ngăn: 4 + 4 hộp xoay và 1 ngăn dưới mái.

- **Phiên bản hiện hành:** _(chưa phát hành)_
- **Trạng thái:** nháp, chưa in thử
- **Mã nguồn đang làm:** [src/gen_thap.py](src/gen_thap.py), xuất file in: [src/xuat_in.py](src/xuat_in.py)
- **Lịch sử:** [CHANGELOG.md](CHANGELOG.md)
- **Ý tưởng tham khảo:** [Tikal Temple Rotating Storage — Matthew Ghost](https://thangs.com/designer/Matthew%20Ghost/3d-model/Tikal%20Temple%20Rotating%20Storage%20%7C%20Hidden%20Compartment%20Box%20%7C%20Desk%20Organizer-1692049) (file trả phí, giấy phép hạn chế). Chỉ xem ảnh công khai; hình học, hoa văn và cơ cấu ở đây vẽ mới, không dùng file gốc.

## Thông số chính

| | |
|---|---|
| Đóng | 177 × 177 × 222 mm |
| Dung tích mỗi hộp | tầng 1: khoảng 235 ml; tầng 2: khoảng 96 ml |
| Mở | tầng 1 xoay 36° → hộp xòe 47°; tầng 2 xoay 29° → hộp xòe 42° |
| Khe | chốt quay 0.4, chốt trong rãnh 0.45, trục 0.4, hộp–hộp 0.7, vành hộp–sàn 0.8 |

## Chi tiết in (PETG, không support)

| # | File | SL | Hướng in |
|---|---|---|---|
| 1 | `de` | 1 | mặt đáy xuống |
| 2 | `hop_1_x4` | 4 | đứng, miệng lên |
| 3 | `san_2` | 1 | cột lên |
| 4 | `chot_x4` | 4 | đứng, nên thêm brim |
| 5 | `hop_2_x4` | 4 | đứng, miệng lên |
| 6 | `san_3` | 1 | úp, chốt lên |
| 7 | `den` | 1 | đứng |
| 8 | `truc` | 1 | mũ xuống bàn, nên thêm brim |
| 9 | `dia_giu` | 1 | lỗ vít xuống bàn |
| 10 | `mai` | 1 | đứng; trần trong bắc cầu 28 mm |

Mua thêm: 1 vít M3 × 12. Tùy chọn: nam châm 6 × 2 (2 viên mỗi hộp, dán keo; đủ bộ 16 viên) để hộp đóng "tách" lại; đệm cao su dán đáy.

## Lắp

1. Đặt 4 `hop_1` lên chốt của `de`, khép lại.
2. Thả 4 `chot` vào lỗ `san_2` từ trên xuống, hạ `san_2` cho chốt vào rãnh của `hop_1`.
3. Đặt 4 `hop_2` lên đầu trên của chốt, khép lại; hạ `san_3` cho chốt vào rãnh `hop_2`.
4. Đặt `den` lên `san_3`, xỏ `truc` từ trên xuống qua lỗ lục giác tới đáy.
5. Lật nghiêng, úp `dia_giu` vào đầu trục (khớp hai mặt phẳng), bắt vít M3. Đậy `mai`.

## Mở

Giữ đế, xoay tầng trên theo chiều kim đồng hồ (nhìn từ trên). Xoay ngược lại để đóng.

## Việc tiếp theo

- [ ] In thử 1 `hop_2` + 1 `chot` kiểm độ trơn của chốt và rãnh
- [ ] In thử cả bộ, ghi phản hồi
