# kep-ghe-gap — Kẹp giữ ghế gấp dán tường

Ghế gấp dựng sát tường; ống khung ấn vào ngàm chữ C dán VHB → ghế không đổ ra.

**Phiên bản hiện hành:** [v4.0.0](releases/v4.0.0/) (ống Ø18, 4 biến thể; `doi-khop-gai` mép ống cách tường 40/115 mm)

## Biến thể

| Biến thể | Mô tả | Mã nguồn | Xuất thử |
|---|---|---|---|
| `don` | Kẹp đơn, 1 ghế. Đế 44×25, ~8 g | `src/don/kep_don.forma` | `work/don/` |
| `doi-ban-le` | Kẹp đôi 2 ghế: giá dán tường + tay bản lề gập lên + gờ chặn bên dưới, không khóa (trục: chốt trụ Ø5 in rời có gai bung, lỗ Ø5.4); tâm 2 ống cách 86 | `src/doi-ban-le/kep_doi.forma` | `work/doi-ban-le/` |
| `doi-noi` | Giá như `doi-ban-le` (chốt trụ Ø5); tay cong liền vào nôi mở miệng lên: thả ống ghế 2 từ trên xuống, nhấc lên là ra | `src/doi-noi/kep_doi_noi.forma` | `work/doi-noi/` |
| `doi-khop-gai` | Như `doi-ban-le` nhưng chốt Ø6 in liền trên giá, tay có miệng hở gài ngang vào chốt (không chi tiết rời). **v4.0.0:** ghế trong ngàm C (đẩy ngang), ghế ngoài móc J (thả trên); bản lề M3 phía trên, mép ống cách tường 40/115 mm, dán VHB | `src/doi-khop-gai/kep_doi_khop_gai.forma` | `work/doi-khop-gai/` |

Dùng chung: `src/gen_profile.py` (biên dạng ngàm; đổi `D` cho ống khác cỡ).

## Thông số chính (v2 nháp)

| | |
|---|---|
| Ống khung | Ø18, lỗ Ø18.3 (khe 0.15/phía) |
| Ngàm | miệng 15.5, càng 1.9, ε = 1.53%, lực rút ~77 N |
| In | PETG; tay `doi-ban-le` cần support dưới khớp |
