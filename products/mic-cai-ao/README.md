# Mic cài áo (mic-cai-ao)

Mic rời kẹp ve áo: capsule electret Ø9.7 trong thân in, lưới chắn trước, kẹp cà vạt liền vòng C; dây 3.5 mm TRRS cắm điện thoại.

- **Phiên bản hiện hành:** _(chưa phát hành)_
- **Trạng thái:** nháp (nhánh `mic-cai-ao/nhap`)
- **Mã nguồn đang làm:** [src/mic_cai_ao.forma](src/mic_cai_ao.forma)

## Chi tiết
| # | Chi tiết | SL | Nguồn |
|---|---|---|---|
| 1 | `than` — thân Ø14 × 26, ổ capsule, khoang hàn, lỗ dây | 1 | in (đứng) |
| 2 | `luoi` — nắp lưới 7 lỗ, ép khít đầu thân | 1 | in (úp) |
| 3 | `kep` — kẹp áo + vòng C bóp vào thân | 1 | in (nằm) |
| — | Capsule electret Ø9.7 × 6.7 (**GIẢ ĐỊNH**), dây mic 3.5 mm TRRS (Ø3.5) ~1.5 m, mút chắn gió lav (tuỳ chọn), keo nóng | | mua |

## Đấu dây (điện thoại cấp nguồn cho electret)
TRRS chuẩn CTIA (iPhone/Android mới): đầu = L, vòng 1 = R, vòng 2 = **GND**, thân = **MIC**.
Capsule 2 chân: chân nối vỏ capsule → GND; chân còn lại → MIC. Điện thoại chỉ có USB-C → dùng adapter USB-C sang 3.5 **có hỗ trợ mic**.
Cố định capsule bằng một chút keo nóng ở mép, nhỏ keo vào lỗ dây để chống giật dây.

## Việc tiếp theo
- [ ] Đo capsule và dây thật → chỉnh ổ, lỗ dây
- [ ] In thử, nghe thử; nếu ù gió thì thêm mút
