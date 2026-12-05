# Hộp bản lề 80×60×43 mm — bản phát hành v1 (2026-12-05)

Hộp nhựa in 3D có bản lề chốt filament và lẫy cánh dẻo (kiểu BoxKit).

## Thư mục

| Thư mục | Nội dung |
|---|---|
| `print/` | File in, **đã xoay đúng hướng in**: `hop_than.stl/.3mf`, `hop_nap.stl/.3mf` |
| `cad/` | `hop_than.step`, `hop_nap.step` (từng chi tiết, vị trí lắp ráp), `hop_ban_le_lap_rap.step/.glb/.obj` (cả bộ) |
| `images/` | Ảnh: đóng 4 góc, đóng iso, mở iso, mở cạnh, mặt cắt lẫy, hướng in |
| `source/` | `hinge_box.forma` — bản sao mã nguồn tại thời điểm phát hành (bản đang làm ở `../../src/`) |

## Danh mục vật tư (BOM)

| # | Chi tiết | SL | Vật liệu | Ghi chú |
|---|---|---|---|---|
| 1 | Thân hộp | 1 | PLA / PETG | ~31 cm³ hình học |
| 2 | Nắp | 1 | PLA / PETG | ~16 cm³ hình học |
| 3 | Chốt bản lề | 1 | Sợi filament Ø1.75 | cắt dài **60 mm** |

## Thông số in khuyến nghị

- Béc 0.4, lớp 0.2 (nắp: 0.12–0.16 cho lẫy đóng êm hơn).
- Thành 3–4 đường viền (perimeter); infill 15–20% (gần như toàn bộ là thành nên ít ảnh hưởng).
- **Không cần support.** Quạt làm mát 100% sau lớp đầu.
- Hướng in:
  - **Thân:** đáy xuống bàn.
  - **Nắp:** mặt trên úp xuống bàn, cánh lẫy dựng đứng.
- PETG dẻo hơn PLA → lẫy bền hơn khi đóng mở nhiều lần.

## Lắp ráp

1. Gỡ bavia ở lỗ bản lề (Ø2.2); nếu chặt, xoáy mũi khoan 2.2 mm bằng tay.
2. Đặt các đốt nắp xen giữa các đốt thân, luồn sợi filament 60 mm qua.
3. Hơ nóng nhẹ hai đầu sợi (bật lửa/mỏ hàn) để tạo đầu chặn, hoặc nhỏ một giọt keo.
4. Đóng mở bản lề vài lần cho trơn.

## Sử dụng

- **Đóng:** ấn nắp xuống, cánh lẫy trượt qua gờ — nghe "tách".
- **Mở:** dùng ngón cái đẩy tai dưới cánh lẫy ra ngoài rồi nhấc nắp.

## Thông số kỹ thuật lẫy

| Thông số | Giá trị |
|---|---|
| Cánh dẻo | rộng 20, dày 1.6, dài ~16 mm |
| Gờ trên thân | rộng 24, nhô 1.5 mm; vát vào 30°; mặt giữ nghiêng âm ~11° |
| Ăn khớp | 1.3 mm |
| Biến dạng khi đóng | ε ≈ 1.2% (giới hạn PLA in trục Z ≈ 1.5%) |
| Khe hở | móc–gờ 0.15, móc–thành 0.2 mm |
| Góc mở nắp | đã kiểm 110°, cách thân 1 mm |

## Tinh chỉnh sau khi in thử

| Hiện tượng | Sửa trong `source/hinge_box.forma` |
|---|---|
| Lẫy lỏng | Tăng độ nhô gờ `_rib` (`-31.5` → `-31.8`); khi đó dời cánh, `_lip`, `_root` và tai kéo ra ngoài thêm 0.3 (mọi toạ độ y của chúng trừ 0.3) để giữ khe 0.2 |
| Lẫy cứng / nứt chân cánh | cánh `box(20, 1.6, 21)` → `box(20, 1.4, 21)` |
| Bản lề kẹt | lỗ `cyl(1.1, ...)` → `cyl(1.2, ...)` |

## Giới hạn đã biết

- Chưa in thử thực tế — các số trên là tính toán + kiểm va chạm số.
- Mặt giữ của gờ/móc là phần treo ~1.5 mm; cần làm mát tốt.
- Hộp không kín nước.

Tham khảo thiết kế: zef/BoxKit (lid_latch_shape), mrWheel/YAPP_Box (snap joins), Fictiv/Formlabs snap-fit guides.
