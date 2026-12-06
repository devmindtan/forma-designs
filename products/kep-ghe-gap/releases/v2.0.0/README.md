# kep-ghe-gap v2.0.0 — 2026-12-06

Kẹp giữ ghế gấp dán tường, ống khung **Ø18**. Không lắp lẫn v1.0.0 (Ø22).

| Biến thể | Dùng cho | Chi tiết in |
|---|---|---|
| `don` | 1 ghế | `kep_don` |
| `doi-ban-le` | 2 ghế, tay bản lề gập lên, chốt rời | `gia`, `tay`, `chot` |
| `doi-khop-gai` | 2 ghế, chốt Ø6 in liền giá, tay gài ngang | `gia`, `tay` |
| `doi-noi` | 2 ghế, ống ghế 2 thả vào nôi | `gia`, `tay`, `chot` |

Mỗi biến thể: `<bien-the>/print` (STL+3MF, đã xoay hướng in), `cad` (STEP từng chi tiết + lắp ráp STEP/GLB/OBJ), `images` (đóng 4 góc, iso, gập, mặt cắt z≈12, hướng in); mã nguồn ở `source/<bien-the>/`.

## Thông số
- Ngàm ống: lỗ Ø18.3 (khe 0.15/phía), miệng 15.5, càng 1.9, ε 1.53%, lực rút ~77 N.
- Kẹp đôi: tâm 2 ống cách **86 mm**. Bản lề trục (10.3, 22), khe đốt 0.2, gờ chặn dưới tay.
- `chot`: trụ Ø5 trong lỗ Ø5.4, mũ Ø9, gai bung Ø5.8 (ε 0.54%).
- `doi-khop-gai`: chốt Ø6, miệng tay 5.7 (ε ≤ 2%).
- `doi-noi`: nôi ri 9.15, thành 2.2, ăn khớp 0.5/phía (ε 0.73%); tay thuôn 7 → 2.2 mm.

## In
- PETG khuyên dùng (PLA được), lớp 0.2, 4 vách, infill 40%.
- Giá/tay: nằm phẳng như file (biên dạng trên bàn, cao 25). Tay `doi-ban-le`/`doi-khop-gai`: cần support dưới khớp.
- File in đã xoay đúng hướng (mặt đáy z=0). `chot` in đứng, mũ úp xuống bàn, không cần support (muốn in nằm cho gai bền hơn thì phải tự xoay và thêm support).

## Lắp & dùng
1. Dán giá bằng băng VHB (đế 44×25), ép 30 s, chờ 24 h trước khi treo.
2. Lồng khớp tay vào giữa hai tai, cắm chốt (hoặc gài tay vào chốt in liền).
3. Ấn ống ghế 1 vào ngàm giá; ghế 2 vào ngàm tay (hoặc thả từ trên xuống nôi). Không dùng ghế 2 thì gập tay sát tường.

## Giới hạn đã biết
- Chưa in thử bản Ø18/86 mm. `doi-noi` tay mảnh gần nôi (~3 mm) — kiểm tra độ cứng khi in thử.
- Hướng gờ chặn giả định bản lề nằm trên ống 1.
