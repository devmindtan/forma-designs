# xe-tang-tan-cong — xe tăng tấn công (cơ chế bắn + nòng súng)

Phát triển từ [`xe-tang-trinh-sat`](../xe-tang-trinh-sat/) v1.2.0: dùng lại khung xích, motor, ESP32-CAM; thêm tháp pháo có nòng và cơ chế bắn.

**Trạng thái:** đã phát hành module súng xoay tay **[v2.0.0](releases/v2.0.0/)**. Tháp pháo và gắn lên xe chưa làm.

- **Phiên bản theo bộ phận** (người dùng 2026-12-16): súng giữ dãy `releases/vX.Y.Z` (hiện v2.0.0); mỗi bộ phận khác có dãy số riêng `releases/<bo-phan>/vX.Y.Z`, tag `xe-tang-tan-cong/<bo-phan>/vX.Y.Z`.
- **Bộ phận đang nghiên cứu** (mỗi bộ phận một thư mục `src/<bo-phan>/`, viewer hiện riêng từng cái):
  - `src/sung.forma` + `gen_sung.py` — súng (đã phát hành v2.0.0)
  - `src/vi-sai-kep/` — hộp vi sai kép quay tay: **[vi-sai-kep v1.0.2](releases/vi-sai-kep/v1.0.2/)** (nới lỗ thép, bánh răng trơn hơn)
  - `src/khung-xe/` — thân dưới (nháp, chờ hộp vi sai chạy ổn)
- **Kế hoạch khung xe:** [docs/ke-hoach-khung-xe.md](docs/ke-hoach-khung-xe.md)
- **Firmware:** [devmindtan/xe-tang-robot-firmware](https://github.com/devmindtan/xe-tang-robot-firmware) — máy này: `~/Documents/code/xe-tang-robot-firmware` (dùng chung với xe trinh sát; bản bắn bằng tay, không cần firmware)

![](releases/v2.0.0/images/01_lap_rap_iso.png)

## Phiên bản hiện hành: v2.0.0 — súng thiết kế lại
- Quay tay quay khoảng 2.9 vòng (giảm tốc 6:1) để lên đạn, lẫy hãm giữ piston, kéo núm đỏ để bắn. Không dùng điện.
- Piston Ø18 hành trình 25.5 mm, trục thép Ø3 đỡ hai đầu, đạn Ø7.5 × 13, băng đạn 5 viên.
- 15 chi tiết in mới + dùng lại 9 chi tiết v1.1.x. Chi tiết, lắp ráp, BOM: [releases/v2.0.0/README.md](releases/v2.0.0/README.md).
