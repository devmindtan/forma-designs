---
name: mech-design-3dprint
description: Quy tắc thiết kế cơ khí cho chi tiết in 3D FDM (PLA/PETG) trong dự án Forma - lẫy khóa cantilever (công thức biến dạng, góc vào/góc giữ, độ ăn khớp), khe hở lắp ghép, bản lề chốt filament, hộp có nắp, hướng in, bo góc chân dầm, độ dày thành tối thiểu. Dùng TRƯỚC khi thiết kế hoặc sửa lẫy, khớp, bản lề, nắp hộp, ngàm, hoặc bất cứ chi tiết nào phải lắp ghép/chịu uốn. English triggers - snap fit, cantilever latch, clearance, tolerance, hinge, lid, enclosure, print orientation, FDM design rules.
---

# Thiết kế cơ khí cho in FDM

Nguồn (đã đọc 2026-12-05): Fictiv snap-fit guide, Formlabs snap-fit enclosures, OpenAT Design Guide (Makers Making Change), BOSL2 (OpenSCAD) hinges.scad / joiners.scad, BASF/Bayer snap-fit manuals (qua trích dẫn). Số liệu là điểm xuất phát — luôn in mẫu thử (test coupon) trước khi in cả bộ.

## Quy trình bắt buộc cho mọi chi tiết lắp ghép

1. **Xác định hướng in trước khi vẽ.** Chi tiết uốn (dầm lẫy, bản lề dẻo) phải nằm trong mặt XY của bàn in. Dầm in dọc trục Z: độ giãn dài đứt giảm ~50%, bền kéo giảm 20–30% → **giảm biến dạng cho phép 50%**.
2. **Tính biến dạng dầm** (mục 2), không đoán.
3. **Chọn góc giữ theo yêu cầu tháo** (mục 3).
4. **Đặt khe hở** theo bảng mục 4.
5. **Kiểm tra va chạm** ở trạng thái đóng (`clearance(a,b)` trong Forma) và kiểm tra độ cong tối đa khi lắp.
6. **Không để thành < 2 đường in** (0.8 mm với béc 0.4); vùng chịu lực ≥ 1.6–2 mm.

## 2. Lẫy cantilever — công thức

```
ε = 1.5 · t · y / L²          (dầm tiết diện đều, gốc cứng, Q=1)
y_max = ε_cho_phép · L² / (1.5 · t)
Lực uốn P = b · t² · E · ε / (6 · L)
Lực lắp W = P · (μ + tanα) / (1 − μ·tanα)     μ ≈ 0.3–0.5 cho nhựa in
```
t = độ dày dầm, y = độ cong khi móc vượt gờ (= độ sâu móc + khe hở), L = chiều dài dầm từ gốc tới móc, b = bề rộng, α = góc vào.

**Biến dạng cho phép (dùng một lần/vài lần lắp):** PLA 4–8% (Fictiv) → thiết kế cho **≤ 2%** nếu lắp nhiều lần, **≤ 1–1.5%** nếu dầm in theo Z. ABS ~7%, Nylon 4–15%. PETG: chưa có nguồn — dùng như PLA.

**Kinh nghiệm hình học:**
- L/t ≥ 8 cho PLA; móc dài hơn → ít ứng suất ở gốc (Formlabs).
- Thu côn dầm (gốc dày → ngọn mỏng ~50–60%) giảm biến dạng gốc rõ rệt (nghiên cứu: dầm đều có biến dạng cao hơn 46%).
- Bo/vát chân dầm R ≈ 0.5·t — chân dầm vuông là chỗ gãy đầu tiên.
- Độ ăn khớp tham khảo: 1–1.5 mm cho hộp nhỏ; Formlabs dùng 1.2 mm, ≥ 2 mm là "rất chặt".
- Bề rộng không làm tăng biến dạng, chỉ tăng lực — muốn chắc hơn mà không cứng tay hơn thì **tăng bề rộng hoặc thêm lẫy**, không tăng độ sâu móc.

## 3. Góc vào / góc giữ

| Góc giữ (return) | Hành vi |
|---|---|
| = góc vào (~30–45°) | tháo được bằng cách kéo, lực tháo ≈ lực lắp |
| 45–70° | giữ chắc, tháo bằng tay mạnh |
| 90° (mặt vuông) | **không tháo được** nếu không có cách nhả: tay kéo / cửa sổ nhả / nút bấm |

Góc vào 25–35° cho cảm giác "tách" nhẹ. Hộp đựng đồ dùng hằng ngày: mặt giữ 90° + tay kéo nhả, hoặc 60–70° nếu muốn giật mở được.

## 4. Khe hở (FDM, béc 0.4, lớp 0.2)

| Mối ghép | Khe hở mỗi phía |
|---|---|
| Chặt / ép | 0.1–0.15 |
| Lẫy, móc vào hốc | 0.2–0.3 |
| Trượt, xoay, khớp lẫy kiểu vây | 0.4 (OpenAT) |
| Bản lề in tại chỗ: giữa các đốt | 0.2–0.4 (BOSL2 seg_gap 0.2, leaf_gap 0.4) |
| Lỗ chốt filament 1.75 | lỗ 2.0–2.2 (ép nhẹ 2.0 ở một bên, xoay 2.2 bên kia) |
| Nắp đậy có gờ (lip/rabbet) | 0.2–0.3 |
| PCB vào thành hộp | 0.5–1.5 (FDM có cong vênh) |

Lớp đầu (elephant foot) phình ~0.2 → vát 0.4–0.5 mép tiếp xúc bàn in.

## 5. Bản lề hộp

- Đốt bản lề: Ø ≥ 2× lỗ chốt + 2 đường in; khe giữa các đốt 0.2–0.4 theo trục.
- Chốt bằng filament 1.75 (BOSL2 pin_diam mặc định 1.75) — rẻ, thay được.
- Trục bản lề đặt **lệch ra ngoài** mép thân để nắp mở được ≥ 90° mà không đụng thành sau.

## 6. Hộp có nắp — mẫu chuẩn

- Nắp nên có **gờ định vị** (lip) 1.5–3 mm cao, khe hở 0.2–0.3 để căn tâm; lẫy chỉ làm nhiệm vụ giữ, không làm nhiệm vụ căn.
- Lẫy: 1–2 lẫy rộng ≥ 15 mm ở mặt đối diện bản lề, hoặc 2 lẫy hai bên cho hộp không bản lề.
- Hốc khoét vào thành: phần thành còn lại ≥ 1.2 mm, hoặc làm dày cục bộ (pad) quanh hốc.
- Mép trên thân dưới đường móc trượt qua: vát 0.5–1 mm để móc không vấp.

## 7. Overhang & in

- Overhang ≤ 45° so với phương ngang không cần support (OpenAT).
- Lỗ ngang: dùng lỗ hình giọt nước (teardrop) hoặc chấp nhận sụt nhẹ.
- Ghi chú hướng in vào đầu file `.forma`.

## Chọn kiểu lẫy (rút từ thiết kế thực tế — chi tiết ở knowledge/references.md)

| Nhu cầu | Kiểu lẫy |
|---|---|
| Hộp nhỏ, mở bằng ngón tay, vẫn chắc | **Cánh dẻo trên nắp + gờ ngang trên thân**, mặt giữ nghiêng âm nhẹ (BoxKit) |
| Đơn giản nhất, giữ vừa phải | Gờ nửa tròn / 45° + rãnh (YAPP) |
| Khóa thật chắc, chịu va đập | Khóa vali over-center, cánh rời + chốt |
| Tránh | Mặt giữ 90° + tay kéo trên hộp nhỏ (không ai dùng ngoài thực tế) |

Trước khi thiết kế: đọc `knowledge/lessons-learned.md` (bài học theo sản phẩm) và `knowledge/references.md`.

## 8. Chi tiết chịu tải (móc, giá đỡ)

1. **Xác định tải × hệ số an toàn** (giật, va đập: SF ≥ 3).
2. **Tìm khâu yếu nhất trước** — thường là cách gắn (keo VHB ~0.45 kg / 2580 mm² tải tĩnh lâu dài theo 3M), không phải nhựa.
3. **Hướng in để ứng suất uốn nằm trong mặt lớp**: biên dạng chịu uốn đặt nằm trên bàn, đùn theo Z.
4. **Ứng suất uốn σ = 6M/(b·t²)**; dầm cong nhân hệ số thớ trong (~1 + 0.3·t/r_trong). Giữ σ (có SF) ≤ ~15 MPa, σ khi treo thường ≤ ~10 MPa (PLA chảy dão khi treo lâu; PETG tốt hơn).
5. **Thuôn dầm** từ gốc (dày) ra đầu (mỏng) để ứng suất đều; **bo lõm R ≥ 0.5·t** ở gốc; bán kính uốn trong ≥ ~0.8·t.
6. Đế cao, tải ở đáy đế → cánh tay đòn chống bong keo lớn.

## Checklist trước khi xuất

- [ ] Có bảng chỉ tiêu nghiệm thu (CLAUDE.md) và MỌI mục = Đạt, kèm số đo
- [ ] Kích thước linh kiện mua có nguồn (bản vẽ/đo); chưa có → GIẢ ĐỊNH đã báo
- [ ] Phần đắp thêm cắt theo đường bao vỏ; không gờ/bậc ở chỗ nối
- [ ] Phụ kiện rời lắp được không cần tháo chi tiết khác

- [ ] Hướng in mỗi phần đã ghi; dầm uốn nằm XY (hoặc đã giảm ε 50%)
- [ ] ε tính ra ≤ giới hạn, ghi số vào comment
- [ ] Góc giữ phù hợp cách mở; có cách nhả nếu 90°
- [ ] Chân dầm có bo/vát
- [ ] Khe hở theo bảng; `clearance()` trạng thái đóng = CLEAR
- [ ] Vát/bo **cùng một kích thước và kiểu** cho mọi cạnh lộ ra (trừ vát chống phình đáy); chi tiết liền mạch dựng từ một biên dạng để đường vát chạy liền
- [ ] Thành mỏng nhất ≥ 0.8 (chịu lực ≥ 1.2)
- [ ] **Kiểm tra hở**: tô đỏ chi tiết bên trong, render vỏ 6 hướng + lật úp — không lộ đỏ ngoài lỗ có chủ ý
