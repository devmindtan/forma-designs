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
Chỉ phát hành khi người dùng nói rõ "chốt/phát hành"; "chọn phương án" chưa phải phát hành.

Tên thư mục sản phẩm: kebab-case không dấu (`hop-ban-le`). Tên file xuất: tiếng Việt không dấu, gạch dưới.

## Đánh số phiên bản (MAJOR.MINOR.PATCH)

- **PATCH** (1.0.1): chỉnh dung sai/khe hở sau in thử, sửa lỗi nhỏ; chi tiết vẫn lắp lẫn với bản cũ.
- **MINOR** (1.1.0): thêm tính năng tương thích (vách ngăn, chữ, lỗ treo…).
- **MAJOR** (2.0.0): đổi cơ cấu/kích thước, không lắp lẫn với bản cũ (vd đổi kiểu lẫy).
- **0.x**: các vòng lặp trước bản phát hành đầu tiên — lưu ở `archive/`, ghi trong CHANGELOG.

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
     STEP/GLB/OBJ), `images/` (đóng 4 góc, iso, mở, mặt cắt, hướng in, **ảnh tách rời** nếu nhiều chi tiết), `source/` (bản sao `.forma`), `README.md`
     (BOM, thông số in, lắp ráp, sử dụng, thông số kỹ thuật, bảng tinh chỉnh, giới hạn đã biết).
   - Ngoại lệ bất biến: **render lại ảnh** (màu, góc nhìn) không đổi hình học → được ghi đè ảnh trong `images/`, không tính phiên bản (người dùng 2026-12-05).
   - Thêm mục vào `CHANGELOG.md`, cập nhật phiên bản hiện hành ở README sản phẩm và README gốc.
   - Ghi bài học mới vào `knowledge/lessons-learned.md`; nếu thành quy tắc chung thì thêm vào skill.
4. **Commit sau MỖI việc hoàn thành** (quy tắc người dùng 2026-12-05): `git add` + `git commit` với message tiếng Việt
   dạng `<san-pham>: <việc đã làm>` (vd `num-cua-nho: thiết kế bản nháp Ø20`). Phát hành thì gắn tag `<san-pham>/vX.Y.Z`.
   Commit xong thì **push luôn** lên `origin main` kèm tag (`git push origin main --tags`) — người dùng 2026-12-10.
5. **Nhánh riêng cho thay đổi đang làm** (người dùng 2026-12-10): mỗi việc sửa thiết kế làm trên nhánh `<san-pham>/<viec>`
   (vd `banh-xich-robot/vit-m2x8`), commit + push nhánh đó. Chỉ gộp (`git merge --no-ff`) vào `main` khi người dùng
   xác nhận xong. Kèm ảnh render cận cảnh chỗ vừa sửa (mặt cắt nếu là chi tiết bên trong).
6. **Phản hồi in thử**: ghi vào CHANGELOG mục "Phản hồi in thử" của phiên bản đó → bản vá PATCH.

## Web xem 3D (viewer/)

Cảnh lắp ráp đặt tên `work/lap*.forma` / `work/xe*.forma` để viewer tự nhận. Tên chi tiết có đuôi số được gom nhóm.
Không đưa `viewer/node_modules`, `viewer/.cache` lên git.

## Màu render (đồng nhất, người dùng yêu cầu 2026-12-05)

Mọi chi tiết (trừ `hop-ban-le` giữ màu xanh/cam riêng) dùng `mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)` (xám nhạt — thấy rõ bóng đổ, vát).
Lắp ráp nhiều chi tiết: chi tiết thứ hai dùng xám đậm `(0.55, 0.57, 0.6)`.

## Quy tắc máy

Export/render nặng tuân thủ quy tắc 10% tài nguyên trong CLAUDE.md toàn máy. Không có Blender → không xuất `.blend`.
