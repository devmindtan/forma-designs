# Kê bàn viết nghiêng — v1.0.0 (2026-12-09)

Kê đặt lên bàn thấp, mặt viết A4 (320 × 250) nghiêng **10° / 15° / 20°** để đỡ cúi cổ. Mặt viết phẳng hoàn toàn (chỉ có gờ chặn giấy 4 mm bo tròn), mọi chân đỡ nằm bên dưới. In được trên **Ender-3 V3 SE (220 × 220)**: mặt chia 4 mảnh ghép mộng đuôi én + bu-long.

## Thư mục

| Thư mục | Nội dung |
|---|---|
| `print/stl/`, `print/3mf/` | 11 file chi tiết, đã xoay đúng hướng in |
| `cad/` | STEP từng chi tiết; lắp ráp `ke_ban_lap_rap.step/.glb/.obj` (ở 15°) |
| `images/` | 01 lắp ráp 4 góc · 02 iso · 03 ba nấc góc · 04 nhìn từ dưới · 05 mặt cắt qua ray giữa · 06 hướng in mảnh mặt · 07 tách rời (đánh số) |
| `source/` | `ke_ban_nghieng.forma`, `gen_ke_ban.py` (tham số), `kiem_tra_xoay.py` (quét va chạm khi xoay) |

## Danh mục chi tiết in (số khớp ảnh 07)

| Số | File | SL in | Kích thước in | Ghi chú |
|---|---|---|---|---|
| 1 / 2 | `manh_truoc_trai`, `manh_truoc_phai` | 1 + 1 | 168 × 133 × 20 | úp mặt viết xuống bàn in |
| 3 / 4 | `manh_sau_trai`, `manh_sau_phai` | 1 + 1 | 168 × 125 × 20 | |
| 5 / 6 | `go_trai`, `go_phai` | 1 + 1 | 160 × 24 × 20 | up mặt áp vào gân xuống bàn; không support |
| 7 / 8 | `giang` | **2** | 160 × 11 × 6 | thanh giằng sau, giống hệt nhau |
| 9 / 10 / 11 | `ray_trai`, `ray_giua`, `ray_phai` | 1 + 1 + 1 | 207 × 14 × 26 | nằm phẳng |
| 12–14 | `chan_chong` | **3** | 70 × 12 × 8 | nằm phẳng |

Nhựa: ~480–580 g **PETG** (thể tích đặc ~600 cm³).

## Vật tư mua

| Vật tư | SL | Dùng cho |
|---|---|---|
| Bu-long M5 × 20 đầu dù | 4 | bản lề + chân chống ray trái/phải |
| Bu-long M5 × 30 | 2 | bản lề + chân chống ray giữa (qua 2 vấu) |
| Tán khóa nylon (nylock) M5 + long đền | 6 | các trục xoay — chỉ siết vừa đủ xoay |
| Bu-long M4 × 16 + tán + long đền | 8 | ghép 4 mảnh mặt qua gân |
| Bu-long M4 × 25 + tán | 4 | thanh giằng (tán nằm sẵn trong hốc lục giác) |
| Vít M3 × 10 + tán | 4 | gờ chặn giấy |
| Miếng cao su dán | 6 | đáy 3 ray |

## In

- Béc 0.4, lớp 0.2; 3–4 đường viền; infill 20–25 % (mảnh mặt), 40 % (ray, chân chống, giằng).
- Mảnh mặt **úp mặt viết xuống bàn** → mặt viết nhẵn, gân hướng lên, không support.
- Mặt bàn in sạch, phẳng: mảnh 168 × 133 cần bám tốt (brim nếu bị cong mép).

## Lắp

1. Ghép 2 mảnh trước với nhau, 2 mảnh sau với nhau: thả mảnh có lỗ mộng **từ trên xuống** cho mộng đuôi én khớp, rồi siết M4 qua gân ghép.
2. Ghép nửa trước với nửa sau theo cách tương tự.
3. Bắt 2 gờ chặn giấy vào mép trước bằng vít M3.
4. Lắp 3 ray: tai ray giữa lọt **giữa 2 vấu** ở đường ghép giữa; tai ray trái/phải áp vào gân hông. Xỏ M5, vặn tán nylock vừa đủ xoay.
5. Lắp 3 chân chống vào các vấu/gân ở giữa mặt (M5 + nylock).
6. Bắt 2 thanh giằng vào bậc lõm dưới đuôi 3 ray (M4 từ trên xuống, tán nằm trong hốc).
7. Dán cao su dưới ray.

## Sử dụng

- **Đổi góc:** nhấc mép sau của mặt lên, đưa đầu chân chống vào hốc khác trên ray (hốc sau = 10°, giữa = 15°, trước = 20°), hạ xuống.
- Tì tay lên mặt viết thoải mái; **không tì mạnh lên máng bút** (phía trước bản lề).

## Thông số kỹ thuật

| | |
|---|---|
| Mặt viết | 320 × 250, tấm 3 mm + lưới gân sâu 20; gân hông 5 mm làm dầm |
| Điểm đỡ | 3 ray đối xứng: 2 ray ngang mép trái/phải + 1 ray đúng giữa |
| Ứng suất lớn nhất (150 N tì + ấn bút) | 2.9 MPa (giới hạn 10 MPa) |
| Võng giữa nhịp / mép | 0.17 mm / ~0 |
| Chân chống | 59–87 N nén mỗi chân (< 1 MPa) |
| Hành trình xoay | không va chạm 3°–30°; chân chống dư ≥ 21° trước / ~12° sau so với các nấc |
| Khe hở | đuôi én 0.2/phía; tai giữa vấu 0.3/phía; lỗ chốt M5 5.4; hốc chân chống 0.3/phía |

## Bảng tinh chỉnh (`source/gen_ke_ban.py`, chạy lại rồi xuất)

| Muốn | Sửa |
|---|---|
| Mộng đuôi én chật / lỏng | `CL` (0.2) |
| Góc khác | `ANGLES` (hốc ray tự tính lại) |
| Mặt cao hơn | `H0` |
| Chốt xoay chật | `M5_HOLE`, `GAP` |

## Giới hạn đã biết

- Số liệu bền và khe hở là **tính toán + mô phỏng va chạm**, chưa in thử.
- Đầu bu-long và tán chưa dựng trong mô hình (đã kiểm khoảng trống bằng tính tay).
- Không gập phẳng hoàn toàn được (ở 0° mặt đè lên ray).
- Đầu bu-long chốt ở hai mép nhô ra ngoài mép mặt ~3 mm (dùng đầu bằng nếu muốn phẳng).
