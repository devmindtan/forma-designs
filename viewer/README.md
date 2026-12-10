# Forma Viewer — xem mô hình 3D của repo (chạy trên máy)

```bash
cd viewer
npm install        # lần đầu
npm run dev        # mở http://127.0.0.1:5180
```

## Tính năng
- **Danh mục** sản phẩm từ `products/*`: cảnh nháp (`src/**/*.forma`), cảnh lắp ráp (`work/lap*.forma`, `work/xe*.forma`, `work/tach_doc*.forma`), bản phát hành (`releases/vX/source/*.forma`).
- Xuất `.forma` → `.glb` bằng `forma-3d` khi mở (cache trong `.cache/models`, chạy qua `limited`, mỗi lần một việc).
- **Tự tải lại**: sửa/lưu file `.forma` đang xem → xuất lại và cập nhật mô hình, giữ góc nhìn.
- **Chi tiết**: bật/tắt từng chi tiết; tên có đuôi số (`pm0…pm35`) gom nhóm. Bấm tên hoặc bấm vào mô hình để làm sáng.
- **Tách rời**: thanh trượt đẩy chi tiết ra xa tâm.
- **Mặt cắt** theo trục X/Y/Z (trục Forma, Z lên), kéo vị trí, lật phía.
- **Đo**: nút 📏 hoặc phím `M`, bấm 2 điểm → khoảng cách mm và ΔX/ΔY/ΔZ. `F`: vừa khung.
- **Thông tin**: README, CHANGELOG, ảnh + file in nháp (`work/`), từng bản phát hành (ảnh, tải STL/3MF/STEP).

## Cấu trúc
- `server/repo.ts` — quét repo, chặn đường dẫn ra ngoài `products/`.
- `server/plugin.ts` — plugin Vite: `/api/manifest`, `/api/model?path=…`, `/repo/<đường dẫn>`, theo dõi file.
- `src/main.ts` — giao diện three.js.
