# da-penalty — trò chơi đá penalty để bàn

**Trạng thái:** nháp đầu (nhánh `da-penalty/thiet-ke`), chưa phát hành.

- **Firmware:** không cần — bản cơ hoàn toàn, không vi điều khiển.

Hai người chơi:
- **Người đá:** đặt bóng in Ø16 vào lỗ trên nắp che, đẩy núm sang trái / giữa / phải (3 nấc, ±13°), kéo núm lùi ~10 mm rồi thả. Nắp che giấu hướng mâm sút với thủ môn.
- **Thủ môn:** ngồi sau khung thành, nghiêng **cần gạt** trái/phải — cần nối thẳng với thủ môn qua trục chữ D Ø6 nằm sát sàn, thủ môn đổ người ±70° quanh trục ở **chân** theo đúng tay người chơi (cơ hoàn toàn, phản ứng tức thì).

## Chi tiết

| # | Chi tiết | Tên | SL | Hướng in |
|---|---|---|---|---|
| 1 | Sân tấm 1 (phía người đá) 95 × 120 × 2.4 | `san_1` | 1 | đáy xuống |
| 2 | Sân tấm 2 90 × 120 × 2.4 | `san_2` | 1 | đáy xuống |
| 3 | Đế khung thành + lưới + 2 gối trục | `de_thanh` | 1 | đáy xuống |
| 4 | Nắp che mâm sút | `nap_che` | 1 | đứng (nóc bắc cầu) |
| 5 | Xà ngang + khung mái (hở giữa) | `mai_thanh` | 1 | phẳng |
| 6 | Mâm sút | `mam_sut` | 1 | đáy xuống |
| 7 | Cần sút + núm | `can_sut` | 1 | đứng, núm xuống |
| 8 | Đầu sút (dán vào đầu cần) | `dau_sut` | 1 | mặt phẳng xuống |
| 9 | Thủ môn (lỗ D) | `thu_mon` | 1 | nằm, mặt trước xuống |
| 10 | Trục chữ D Ø6 × 37.5 | `truc_tm` | 1 | nằm trên mặt phẳng D |
| 11 | Cần gạt thủ môn | `can_gat` | 1 | nằm, mặt sau xuống |

Ghép: tấm 1 → tấm 2 → đế khung thành bằng đuôi én thả từ trên xuống. Mọi chi tiết ≤ 138 mm, vừa bàn Ender-3 V3 SE (220).

## Mua (GIẢ ĐỊNH — chưa đo thật)
Bi ve Ø16, lò xo nén (trong ≥5.4, ngoài ≤9, dài ~25, dây 0.6), vít M3×8 (~11), vít M3×10 + long đền (cần gạt), keo dán (thủ môn vào trục).

## Lắp thủ môn
1. Dán thủ môn vào đầu trục D (mặt phẳng D hướng lên).
2. Luồn trục từ phía trước qua 2 gối trên đế khung thành.
3. Lắp cần gạt vào đầu sau trục (khớp mặt D), vặn vít M3×10 + long đền vào lỗ đầu trục. Thủ môn và cần kẹp 2 gối → trục không tuột.
