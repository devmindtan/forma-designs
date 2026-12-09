# kep-ghe-gap v3.0.0 — 2026-12-09

Kẹp giữ ghế gấp dán tường, ống khung **Ø18**. **Đổi:** `doi-khop-gai` làm lại hoàn toàn (không lắp lẫn v2.0.0). Ba biến thể còn lại giữ nguyên như v2.0.0 (sao chép lại để đủ bộ).

| Biến thể | Dùng cho | Chi tiết in |
|---|---|---|
| `don` | 1 ghế | `kep_don` |
| `doi-ban-le` | 2 ghế, tay bản lề gập lên, chốt rời | `gia`, `tay`, `chot` |
| `doi-khop-gai` | 2 ghế: **ghế trong ngàm C đẩy ngang, ghế ngoài móc J thả từ trên**; bản lề M3 phía trên | `gia` (1), `tay` (2) |
| `doi-noi` | 2 ghế, ống ghế 2 thả vào nôi | `gia`, `tay`, `chot` |

Mỗi biến thể: `<bien-the>/print`, `cad`, `images`; mã nguồn `source/<bien-the>/`. `doi-khop-gai` tách `print/stl/` và `print/3mf/`.

## doi-khop-gai (mới)

### Cách dùng
- **Ghế trong** (sát tường): đẩy ngang ống trên cùng vào ngàm C, kéo ngang ra. Trước ngàm trống ~7 cm, không phải nhấc.
- **Ghế ngoài:** thả ống vào móc J từ trên xuống, nhấc lên là ra. Muốn đổ ra phải nâng ghế ~15 mm.
- **Chỉ 1 ghế:** gập tay lên dọc tường (đứng nhờ ma sát bản lề).

### Vật tư
| Vật tư | SL |
|---|---|
| Vít M3×25 + tán nylock M3 + 2 long đền | 1 bộ (trục bản lề) |
| Băng VHB dày, 66 × 25 mm | 1 |

### In
- **PETG**, lớp 0.2, **4 vách**, infill ≥ 40 %. Nằm phẳng như file (biên dạng trên bàn, dày 25), **không support**.

### Lắp
1. Lau tường bằng cồn, dán giá (đế 66 × 25), ép 30 s, **chờ 24 h**.
2. Lồng khớp tay vào giữa 2 tai, xỏ vít M3 + long đền, siết nylock vừa chặt để tay gập lên tự đứng mà vẫn xoay được.

### Thông số
| | |
|---|---|
| Tâm 2 ống | 96 mm |
| Ngàm C (ghế trong) | lỗ Ø18.5 (khe 0.25), càng 2.5, ε 2.03 %, lực rút ~177 N |
| Móc J (ghế ngoài) | lòng Ø19, mép trước cao 6, vát loe 1.5 |
| Ghế ngoài kéo xuống 100 N | tay 9.0 MPa, kệ đỡ 9.2 MPa, chốt ~166 N (ép mặt 6 MPa) |
| Kiểm va chạm | tay ngang / gập 45° / 90° không chạm; ống trong kéo ra 30 mm không chạm; ống ngoài thả đứng không vướng |

### Tinh chỉnh (`source/doi-khop-gai/kep_doi_khop_gai.forma`, `source/gen_profile.py`)
| Muốn | Sửa |
|---|---|
| Ngàm C chật / lỏng | `gen_profile.py <out> <t> <khe>` (hiện 2.5, 0.25), dán lại `_kep` |
| Móc J rộng/hẹp | bán kính cắt `cyl(9.5, …)` ở `tay` |

### Giới hạn đã biết
- **Chưa in thử.** Ngàm C vẫn giữ bằng lực uốn (ε chạm 2 %) → lâu ngày có thể lỏng nhẹ; không tăng dày thêm được.
- **VHB:** đủ khi ghế ngoài đứng trên sàn (móc chỉ chống đổ). Treo hẳn ghế lên móc lâu dài → keo bong dần.
- Va mạnh từ dưới có thể hất ghế ngoài khỏi móc J. Tay gập lên chỉ giữ bằng ma sát.

## Các biến thể khác (như v2.0.0)
### Thông số
- Ngàm ống: lỗ Ø18.3 (khe 0.15/phía), miệng 15.5, càng 1.9, ε 1.53%, lực rút ~77 N.
- Kẹp đôi: tâm 2 ống cách **86 mm**. Bản lề trục (10.3, 22), khe đốt 0.2, gờ chặn dưới tay.
- `chot`: trụ Ø5 trong lỗ Ø5.4, mũ Ø9, gai bung Ø5.8 (ε 0.54%).
- `doi-noi`: nôi ri 9.15, thành 2.2, ăn khớp 0.5/phía (ε 0.73%); tay thuôn 7 → 2.2 mm.

### In
- PETG khuyên dùng (PLA được), lớp 0.2, 4 vách, infill 40%.
- Giá/tay: nằm phẳng như file (biên dạng trên bàn, cao 25). Tay `doi-ban-le`: cần support dưới khớp.
- File in đã xoay đúng hướng (mặt đáy z=0). `chot` in đứng, mũ úp xuống bàn, không cần support (muốn in nằm cho gai bền hơn thì phải tự xoay và thêm support).

### Lắp & dùng
1. Dán giá bằng băng VHB (đế 44×25), ép 30 s, chờ 24 h trước khi treo.
2. Lồng khớp tay vào giữa hai tai, cắm chốt (hoặc gài tay vào chốt in liền).
3. Ấn ống ghế 1 vào ngàm giá; ghế 2 vào ngàm tay (hoặc thả từ trên xuống nôi). Không dùng ghế 2 thì gập tay sát tường.

### Giới hạn đã biết
- Chưa in thử bản Ø18/86 mm. `doi-noi` tay mảnh gần nôi (~3 mm) — kiểm tra độ cứng khi in thử.
- Hướng gờ chặn giả định bản lề nằm trên ống 1.
