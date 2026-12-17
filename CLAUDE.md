# forma-designs — quy ước dự án

Thiết kế sản phẩm in 3D bằng Forma (MCP `forma`, ngôn ngữ Forma-Pipe, đơn vị mm).

## Cấu trúc

```
forma-designs/
├── CLAUDE.md                  quy ước này
├── README.md                  danh mục sản phẩm + phiên bản hiện hành
├── .claude/skills/mech-design-3dprint/   quy tắc thiết kế cơ khí (đọc TRƯỚC khi thiết kế)
├── knowledge/                 kiến thức tích lũy
│   ├── lessons-learned.md     nhật ký bài học (mới nhất ở trên), gắn sản phẩm + phiên bản
│   └── references.md          nguồn tham khảo đã đọc (repo, hướng dẫn) + điều rút ra
├── templates/product/         khung README/CHANGELOG cho sản phẩm mới
├── viewer/                    web xem 3D (Vite + three.js, chạy local: `cd viewer && npm run dev`)
└── products/<ten-san-pham>/
    ├── README.md              mô tả, trạng thái, phiên bản hiện hành, thông số chính
    ├── CHANGELOG.md           lịch sử phiên bản (mới nhất ở trên)
    ├── src/<ten>.forma        mã nguồn ĐANG LÀM (chỉ một bản)
    ├── work/                  file nháp: render, export thử — được phép ghi đè/xoá
    ├── archive/               bản .forma trung gian trước phát hành (vX.Y_mo-ta.forma)
    └── releases/vX.Y.Z/       bản phát hành — KHÔNG BAO GIỜ sửa sau khi tạo
        ├── README.md  print/  cad/  images/  source/
```

### Sản phẩm có nhiều biến thể (người dùng 2026-12-05)

Một sản phẩm, nhiều biến thể (vd `kep-ghe-gap`: `don`, `doi-ban-le`) — chung một số phiên bản, mỗi biến thể một thư mục con:

```
products/<san-pham>/
├── src/<bien-the>/*.forma      mã nguồn từng biến thể; file dùng chung (gen_*.py…) để ở src/
├── work/<bien-the>/            nháp + xuất thử từng biến thể (STL/3MF/STEP, ảnh)
└── releases/vX.Y.Z/
    ├── README.md               chung: bảng biến thể, mỗi biến thể một mục BOM/lắp/thông số
    ├── <bien-the>/print|cad|images/
    └── source/<bien-the>/
```

Tên biến thể kebab-case không dấu. README sản phẩm có bảng "Biến thể". Sản phẩm một biến thể giữ cấu trúc phẳng.

### Sản phẩm nhiều bộ phận — phiên bản riêng từng bộ phận (người dùng 2026-12-16)

Sản phẩm lớn làm theo bộ phận (vd `xe-tang-tan-cong`: súng, `vi-sai-kep`, `khung-xe`): mỗi bộ phận `src/<bo-phan>/`, phát hành
`releases/<bo-phan>/vX.Y.Z/` (cấu trúc như bản phẳng), **dãy số riêng** bắt đầu v1.0.0, tag `<san-pham>/<bo-phan>/vX.Y.Z`. Dãy
`releases/vX.Y.Z` cũ giữ cho bộ phận đầu tiên. Viewer: nháp bộ phận so với `releases/<bo-phan>/` mới nhất.

Chỉ phát hành khi người dùng nói rõ "chốt/phát hành"; "chọn phương án" chưa phải phát hành.

Tên thư mục sản phẩm: kebab-case không dấu (`hop-ban-le`). Tên file xuất: tiếng Việt không dấu, gạch dưới.

## Đánh số phiên bản (MAJOR.MINOR.PATCH)

**Tăng từng bậc nhỏ** (người dùng 2026-12-11 — trước đó nhảy v1 → v2 → v4 quá nhanh):
- **PATCH** (1.0.1): mặc định cho sửa dung sai/khe hở, sửa lỗi, chỉnh nhỏ sau in thử.
- **MINOR** (1.1.0): thêm/đổi tính năng, chi tiết mới, đổi cơ cấu — kể cả khi không lắp lẫn với bản cũ (ghi rõ "không lắp lẫn" trong README/CHANGELOG).
- **MAJOR** (2.0.0): **chỉ khi người dùng nói rõ** (thiết kế lại hoàn toàn / thế hệ mới).
- Mỗi lần chốt chỉ tăng **một bậc** so với bản phát hành trước, dù nháp có nhiều thay đổi.
- **Nháp** không mang số phiên bản riêng: gọi "nháp sau vX.Y.Z", CHANGELOG ghi mục "Nháp — ngày (nhánh …)". Bản .forma trung gian vẫn lưu `archive/`.

## Chỉ tiêu nghiệm thu — kiểm đạt rồi mới báo xong (người dùng 2026-12-14)

Mỗi việc thiết kế/sửa, TRƯỚC khi vẽ: viết danh sách **chỉ tiêu đo được** (vào comment đầu `.forma` hoặc CHANGELOG nháp), vd
"nắp không lòi ra ngoài vỏ: `cut(_ngoai)` = 0", "lắp được không tháo núm", "khe dây 4.0 ± 0.2". TRƯỚC khi báo xong:
chạy kiểm từng chỉ tiêu, báo bảng **Chỉ tiêu | Cách kiểm | Kết quả (Đạt/Chưa)**. Còn mục "Chưa" → sửa tiếp, không kết thúc
(trừ khi cần người dùng quyết; khi đó nói rõ mục nào chưa đạt). Chỉ tiêu tối thiểu mọi lần:
1. **Linh kiện mua**: kích thước lấy từ bản vẽ nhà SX / số người dùng đo; chưa xác minh → ghi GIẢ ĐỊNH và hỏi.
2. **Va chạm**: mọi cặp chi tiết (đóng + mở/hành trình) giao = 0, trừ ép có chủ đích (ghi số).
3. **Không lòi/không gờ thừa**: chi tiết thêm vào nằm trong đường bao (`cut(_ngoai)` = 0), chỗ nối phẳng liền.
4. **Lắp/tháo được**: mô tả thứ tự lắp; không cần bẻ/tháo chi tiết khác; khe hở theo bảng skill.
5. **In được**: watertight, 1 khối, overhang ≤ 45° theo hướng in, thành ≥ 0.8 (chịu lực ≥ 1.2).
6. **Người dùng thấy được**: cảnh hiện trên viewer (src/work hoặc nhánh), ảnh cận chỗ sửa, ảnh tách rời nếu ≥ 2 chi tiết.
7. **Chốt** = phát hành ngay: tạo `releases/`, gộp `main`, tag, push; kiểm viewer không còn "Nháp" cho sản phẩm đó.

## Quy trình làm việc

1. **Thiết kế/sửa**: nạp skill `mech-design-3dprint`, đọc `knowledge/lessons-learned.md`. Sửa `src/*.forma`;
   ghi số tính toán (ε, khe hở, hướng in) vào comment đầu file. Render/kiểm tra xuất vào `work/`.
   Forma không nạp file trực tiếp: dán nội dung `.forma` vào `eval`. Biến `_tmp` không giữ giữa các lần eval.
   **Sản phẩm có từ 2 chi tiết trở lên** (người dùng 2026-12-09): mỗi lần gửi bản nháp/phát hành phải kèm **ảnh tách rời
   (exploded view)** — các chi tiết dời ra xa nhau theo hướng lắp, đủ khe để thấy từng cái, giữ màu phân biệt; lưu
   `work/tach_roi.png` (nháp) và `images/0x_tach_roi.png` (phát hành). Ảnh tách rời dạng **lưới gọn**: chi tiết đặt
   theo hàng theo nhóm, nhìn từ trên, mỗi chi tiết một **số** (`text3d`) khớp bảng chi tiết trong README.
   File in nháp: `work/in/forma/` (nguồn từng chi tiết), `work/in/stl/`, `work/in/3mf/` — không trộn chung một thư mục.
2. **Kiểm tra trước phát hành**: checklist trong skill + `clearance()` trạng thái đóng và mở + mặt cắt qua
   chi tiết lắp ghép + `inspect(lint=true)`.
3. **Phát hành** (chỉ khi người dùng chốt):
   - Tạo `releases/vX.Y.Z/` với `print/stl/` và `print/3mf/` (tách theo loại file, đã xoay hướng in; người dùng 2026-12-09), `cad/` (STEP từng chi tiết + lắp ráp
     STEP/GLB/OBJ — GLB lắp ráp tên `*_lap_rap.glb`, web dùng file này để hiện phiên bản ở trạng thái lắp ráp), `images/` (đóng 4 góc, iso, mở, mặt cắt, hướng in, **ảnh tách rời** nếu nhiều chi tiết), `source/` (bản sao `.forma` + cảnh lắp ráp `lap_rap.forma` nếu có), `README.md`
     (BOM, thông số in, lắp ráp, sử dụng, thông số kỹ thuật, bảng tinh chỉnh, giới hạn đã biết).
   - Ngoại lệ bất biến: **render lại ảnh** (màu, góc nhìn) không đổi hình học → được ghi đè ảnh trong `images/`, không tính phiên bản (người dùng 2026-12-05).
   - Thêm mục vào `CHANGELOG.md`, cập nhật phiên bản hiện hành ở README sản phẩm và README gốc.
   - Ghi bài học mới vào `knowledge/lessons-learned.md`; nếu thành quy tắc chung thì thêm vào skill.
4. **Commit sau MỖI việc hoàn thành** (quy tắc người dùng 2026-12-05): `git add` + `git commit` với message tiếng Việt
   dạng `<san-pham>: <việc đã làm>` (vd `num-cua-nho: thiết kế bản nháp Ø20`). Phát hành thì gắn tag `<san-pham>/vX.Y.Z`.
   Commit xong thì **push luôn** lên `origin main` kèm tag (`git push origin main --tags`) — người dùng 2026-12-10.
5. **Nhánh riêng cho thay đổi đang làm** (người dùng 2026-12-10): mỗi việc sửa thiết kế làm trên nhánh `<san-pham>/<viec>`
   (vd `xe-tang-robot/vit-m2x8`), commit + push nhánh đó. Chỉ gộp (`git merge --no-ff`) vào `main` khi người dùng
   xác nhận xong. Kèm ảnh render cận cảnh chỗ vừa sửa (mặt cắt nếu là chi tiết bên trong).
6. **Phản hồi in thử**: ghi vào CHANGELOG mục "Phản hồi in thử" của phiên bản đó → bản vá PATCH.

## Firmware (người dùng 2026-12-14)

Sản phẩm có vi điều khiển: **không viết firmware trong repo này và không viết firmware trong session thiết kế** — firmware ở
repo riêng (`~/Documents/code/<san-pham>-firmware`, do session khác làm). README sản phẩm phải có dòng `- **Firmware:** <đường dẫn repo>`
và mục "Mạch" ghi chân nối (giao tiếp cho firmware).

## Web xem 3D (viewer/)

Mọi phiên bản hiện ở **trạng thái lắp ráp** (người dùng 2026-12-11), mặc định mở bản mới nhất:
- **Phát hành**: GLB lắp ráp trong `releases/vX/[bien-the/]cad/` (ưu tiên `*_lap_rap.glb`).
- **Nháp**: chỉ hiện khi hình học `src/` khác nguồn bản phát hành mới nhất (đổi màu/comment không tính). Cảnh nháp =
  `work/[bien-the/](lap|xe)*.forma`, không có thì file `src`. Chốt xong → nháp tự biến mất; sửa tiếp → nháp hiện lại.
Tên chi tiết có đuôi số được gom nhóm. Không đưa `viewer/node_modules`, `viewer/.cache` lên git.

## Màu render (đồng nhất, người dùng yêu cầu 2026-12-05)

Mọi chi tiết (trừ `hop-ban-le` giữ màu xanh/cam riêng) dùng `mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)` (xám nhạt — thấy rõ bóng đổ, vát).
Lắp ráp nhiều chi tiết: chi tiết thứ hai dùng xám đậm `(0.55, 0.57, 0.6)`.

## Quy tắc máy

Export/render nặng tuân thủ quy tắc 10% tài nguyên trong CLAUDE.md toàn máy. Không có Blender → không xuất `.blend`.

## Kho chi tiết thừa (người dùng 2026-12-16)
Chi tiết đã in nhưng bị thay bởi bản mới (trước hết là bánh răng) ghi vào `kho/linh-kien-thua.json` kèm thông số (số răng, module, dày, lỗ, khoảng tâm đã chạy, file STL). Xem/sửa số lượng ở trang **📦 Kho thừa** của viewer (`viewer/kho.html`). Khi thiết kế mới, xem kho trước để dùng lại.
**Người dùng gửi ảnh chi tiết thừa** → nhận ra chi tiết (so với STL các bản phát hành), lưu ảnh vào `kho/anh/<id>.<đuôi>`, thêm/cập nhật mục trong JSON (thông số, nguồn, `anh`, số lượng); không chắc là chi tiết nào thì hỏi.
