# da-penalty — trò chơi đá penalty để bàn

**Trạng thái:** nháp đầu (nhánh `da-penalty/thiet-ke`), chưa phát hành.

- **Firmware:** không cần — bản cơ hoàn toàn, không vi điều khiển.

Hai người chơi:
- **Người đá:** thả bóng in Ø16 vào lỗ trên nắp che. Máng sút nằm trên **khớp cầu**: cầm núm phía sau lái máng **tự do mọi hướng** — trái/phải, chúi xuống (sệt) hay ngóc lên (bổng); ma sát giữ nguyên góc. 2 ngón kẹp nhẹ giữ bóng ở mũi máng. Kéo núm lùi ~10 mm rồi thả. Nắp che giấu hướng và độ cao.
- **Thủ môn:** ngồi sau khung thành, nghiêng **cần gạt** trái/phải — cần nối thẳng với thủ môn qua trục chữ D Ø6 nằm sát sàn, thủ môn đổ người ±70° quanh trục ở **chân** theo đúng tay người chơi (cơ hoàn toàn, phản ứng tức thì).

## Chi tiết

| # | Chi tiết | Tên | SL | Hướng in |
|---|---|---|---|---|
| 1 | Sân tấm 1 (chỗ đá) 100 × 140 | `san_1` | 1 | đáy xuống |
| 2 | Sân tấm 2 100 × 60 | `san_2` | 1 | đáy xuống |
| 3 | Sân tấm 3 105 × 140 | `san_3` | 1 | đáy xuống |
| 4 | Sân tấm 4 105 × 60 | `san_4` | 1 | đáy xuống |
| 5 | Đế khung thành + lưới + 2 gối trục (miệng 150 × 72) | `de_thanh` | 1 | đáy xuống |
| 6 | Xà ngang + khung mái | `mai_thanh` | 1 | phẳng |
| 7 | Nắp che mâm sút | `nap_che` | 1 | đứng |
| 8 | Đế khớp cầu (cốc 6 ngón) | `de_khop` | 1 | đáy xuống |
| 9 | Máng sút (2 ngón kẹp bóng) | `mang_sut` | 1 | đáy xuống |
| 10 | Chốt cầu Ø16 (vít vào đáy máng) | `chot_cau` | 1 | mặt cắt phẳng xuống, support |
| 11 | Cần sút + núm | `can_sut` | 1 | đứng, núm xuống |
| 12 | Đầu sút (dán vào cần) | `dau_sut` | 1 | mặt phẳng xuống |
| 13 | Thủ môn (lỗ D) | `thu_mon` | 1 | nằm |
| 14 | Trục chữ D Ø6 | `truc_tm` | 1 | nằm trên mặt D |
| 15 | Cần gạt thủ môn | `can_gat` | 1 | nằm |
| 16, 17 | Bóng nửa A, nửa B | `bong_a`, `bong_b` | 1+ | mặt phẳng xuống |

Sân 200 × 205 chia 4 tấm, ghép đuôi én thả từ trên xuống (đường ghép x 45, y 40 — tránh trục mâm). Lớn nhất 140 mm, vừa bàn Ender-3 V3 SE.

## Mua (GIẢ ĐỊNH — chưa đo thật)
Lò xo nén (trong ≥5.4, ngoài ≤9, dài ~25, dây 0.6), vít M3×8 (~11 + 2 cho trục nghiêng máng), vít M3×10 + long đền (cần gạt), keo dán (thủ môn vào trục).

## Lắp thủ môn
1. Dán thủ môn vào đầu trục D (mặt phẳng D hướng lên).
2. Luồn trục từ phía trước qua 2 gối trên đế khung thành.
3. Lắp cần gạt vào đầu sau trục (khớp mặt D), vặn vít M3×10 + long đền vào lỗ đầu trục. Thủ môn và cần kẹp 2 gối → trục không tuột.
