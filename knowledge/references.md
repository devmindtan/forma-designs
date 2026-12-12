# Nguồn tham khảo đã đọc

Mỗi mục: nguồn · ngày đọc · điều rút ra. Quy tắc chung đã chắt lọc nằm trong skill `mech-design-3dprint`.

## Thiết kế thực tế (mã nguồn mở, đã đọc code)

- **BoxKit** — https://github.com/zef/BoxKit · 2026-12-05 · `BoxKit.scad: lid_latch_shape()`
  Lẫy là cánh gắn nắp, in nằm, móc trượt qua "edge cap" của thân. Điểm giữ có mặt nghiêng âm rất nhẹ
  (lùi 0.2 mm trên ~0.7 mm cao), không vuông 90°. Bo R1 ở mép dẫn, R0.2 ở mũi. `latch_clearance = 0.1`.
  Tác giả báo: các lớp in làm vướng khi đóng → in lớp 0.1 hoặc chà nhẹ.
  → **Dùng cho hop-ban-le v1.0.0.**
- **YAPP_Box** — https://github.com/mrWheel/YAPP_Box · 2026-12-05 · `YAPPgenerator_v3.scad: printSnapJoins()`
  Gờ lồi trên thân là nửa trụ Ø = độ dày thành (ăn khớp = ½ thành) hoặc "kim cương" 45° (cạnh = thành/√2,
  ép dẹt 0.6); nắp có rãnh khớp. Không có mặt 90° → in không cần support, tháo được bằng lực tay.
- **Penguin Case** — https://github.com/ctag/penguin_case · 2026-12-05
  Khóa vali rời: cánh xoay quanh chốt trên thân, móc gờ trên nắp, over-center. Chắc nhất; nhiều chi tiết.
- **Hộp tackle Plano / Daiwa** (mô tả sản phẩm, đánh giá) · 2026-12-05
  Một lẫy dài suốt mặt trước giữ nắp không cong giữa; hộp nhỏ trong suốt: cánh dẻo trên nắp + gờ trên thân,
  mở bằng ngón cái nâng cánh.
- **Patent US11738914** (YETI, lẫy có lò xo) · 2026-12-05 — kim loại + lò xo, không áp dụng cho in FDM.

**Rút ra:** hộp nhỏ thực tế không dùng mặt giữ 90° + tay kéo; dùng gờ tròn/45° hoặc mặt nghiêng âm nhẹ.
Muốn khóa thật chắc → khóa vali over-center.

Không đọc được (chặn truy cập tự động, HTTP 403): Printables, MakerWorld, Fabbaloo.

## Hướng dẫn thiết kế

- Fictiv — https://www.fictiv.com/articles/how-to-design-snap-fit-components — công thức ε, lực lắp, biến dạng
  cho phép (PLA 4–8%), giảm 50% khi in theo Z, góc giữ 90° không tháo được.
- Formlabs — https://formlabs.com/uk/blog/designing-3d-printed-snap-fit-enclosures/ — ví dụ lẫy 1.2 mm / dài 20 mm,
  ≥ 2 mm là rất chặt; in chịu lực theo XY.
- OpenAT Design Guide — https://makersmakingchange.github.io/OpenAT_Design_Guide/Design_Elements_For_3D_Printed_Parts/Snap_Fits.html
  — khe 0.4 cho lẫy kiểu vây, overhang ≥ 45°.
- BOSL2 — https://github.com/BelfrySCAD/BOSL2/wiki/hinges.scad , joiners.scad — pin 1.75, gap 0.2,
  leaf_gap 0.4, snap_pin clearance 0.2.
- Machine Design — https://www.machinedesign.com/archive/new-equations-make-fastening-plastic-components-snap

## Cơ cấu bắn & bánh răng in FDM (đọc 2026-12-12, cho xe-tang-tan-cong)

- **Bánh răng in FDM** — Sovol (https://www.sovol3d.com/blogs/news/3d-printing-gears-that-actually-work-backlash-orientation-and-material-tips), Instructables "A Practical Guide to FDM 3D Printing Gears", HowToMechatronics "How To 3D Print Gears", QIDI "Fix gears that bind".
  Module **1.5–2** cho béc 0.4 (m < 1 in không ra răng); **≥ 12 răng** (ít hơn răng bị cắt chân); bề rộng răng 8–15 × m;
  bắt buộc có khe răng (backlash) ~0.15 — cách dễ nhất: **tăng khoảng tâm 0.3–0.4**; khoảng tâm chuẩn = m(z1+z2)/2.
  → Đã áp dụng: sung nháp 1 đổi m1 → m1.5, 12 răng, khoảng tâm +0.4.
- **Bánh răng khuyết (sector gear) in nhựa** — các dự án gel blaster: bánh răng khuyết in bằng nhựa dễ toè sau 2–3 băng; ép trục kim loại
  vào bánh răng. → Nên in PETG/PLA+ infill 100 %, răng đầu tiên chịu va đập lớn nhất (khi vào khớp) — có thể làm răng đầu thấp hơn.
- **Băng đạn in** (MakerWorld SURE.T halfDart/Talon mag; Finisher 3.0, Breacher shotgun trên Printables): lò xo băng đạn
  lực đều, lò xo quá cứng làm kẹt cơ cấu tự nạp; thiết kế chừa nhiều khe lò xo để chỉnh lực.

## Công cụ CAD cho agent (đọc 2026-12-12, chưa cài)

- **build123d-mcp** (PyPI, Apache 2.0) — MCP chạy build123d, đo hình, render; kho `bd_warehouse` có bánh răng, ren, vòng bi, ốc vít tham số.
- **agentcad** (github jdilla1277/agentcad, Apache 2.0) — agent viết CadQuery/build123d, tool lo xuất STEP, render, đo.
- **vibe-cading** (CadQuery, AGPLv3, 2026-06) — thư viện bộ sinh tham số, bánh răng trụ chuẩn ISO `SpurGear.from_iso(...)`, có MCP.
- Forma 0.4.6 đã có sẵn `gear(z,m,h,bore)`, `revolve`, `thread`, `loft`, `spec --topic ...` — dùng trước; chỉ thêm tool ngoài khi Forma thiếu.
