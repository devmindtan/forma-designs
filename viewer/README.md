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

## Phòng lab lái thử (`/lab.html`)

Mô phỏng vật lý (Rapier) xe trinh sát bản nháp `products/xe-tang-trinh-sat/work/xe.forma`: lái bằng W/A/S/D, khu thử
phẳng / dốc 15–35° / bậc 10–30 mm / bãi đá / dốc ngang 15–30°. So sánh L298N ↔ TB6612, có/không giảm xóc, pin trên nóc/dưới đáy.
Vật lý ở `src/labsim.ts` (không cần trình duyệt): `npx tsx test/lab_test.ts` chạy các bài thử và in tốc độ, góc nghiêng, có lật không.
Xích: bánh sao/dẫn/tì + con lăn phụ đặt theo đường bao xích (giữa các bánh tì và đoạn xiên trước/sau) để đá không lọt khe;
thân va chạm theo biên dạng thật (mũi/đuôi vát). Hình: mắt xích chạy theo vòng quay bánh sao, lò xo co giãn theo tay đòn.
Giới hạn: không mô phỏng từng mắt xích và độ chùng;
khối lượng bánh/tay đòn được tăng để bộ giải ổn định (trừ phần xích ở thân).

## Phòng lab robot nhện (`/nhen.html`)

Mô phỏng vật lý (Rapier) `products/robot-nhen`: 12 servo SG90 giới hạn mô-men 1.8 kg·cm và tốc độ 0.1 s/60°, dáng đi trot bằng IK,
nghỉ ↔ đứng (Space), cân bằng IMU (B), khu thử phẳng / dốc 10–20° / bàn lắc ±12° / bậc 8–16 mm. Bộ điều khiển trong
`src/nhensim.ts` là mẫu cho firmware. Kiểm không cần trình duyệt: `npx tsx test/nhen_test.ts`.
