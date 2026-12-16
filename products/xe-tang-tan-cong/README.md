# xe-tang-tan-cong — xe tăng tấn công (cơ chế bắn + nòng súng)

Phát triển từ [`xe-tang-trinh-sat`](../xe-tang-trinh-sat/) v1.2.0: dùng lại khung xích, motor, ESP32-CAM; thêm tháp pháo có nòng và cơ chế bắn.

**Trạng thái:** đã phát hành module súng xoay tay **[v1.1.4](releases/v1.1.4/)**. Tháp pháo và gắn lên xe chưa làm.

- **Phiên bản theo bộ phận** (người dùng 2026-12-16): súng giữ dãy `releases/vX.Y.Z` (hiện v1.1.4); mỗi bộ phận khác có dãy số riêng `releases/<bo-phan>/vX.Y.Z`, tag `xe-tang-tan-cong/<bo-phan>/vX.Y.Z`.
- **Bộ phận đang nghiên cứu** (mỗi bộ phận một thư mục `src/<bo-phan>/`, viewer hiện riêng từng cái):
  - `src/sung.forma` — súng (đã phát hành v1.1.4)
  - `src/vi-sai-kep/` — hộp vi sai kép quay tay: **[vi-sai-kep v1.0.0](releases/vi-sai-kep/v1.0.0/)** (chờ in thử)
  - `src/khung-xe/` — thân dưới (nháp, chờ hộp vi sai chạy ổn)
- **Kế hoạch khung xe:** [docs/ke-hoach-khung-xe.md](docs/ke-hoach-khung-xe.md)
- **Firmware:** [devmindtan/xe-tang-robot-firmware](https://github.com/devmindtan/xe-tang-robot-firmware) — máy này: `~/Documents/code/xe-tang-robot-firmware` (dùng chung với xe trinh sát; bản bắn bằng tay, không cần firmware)

![](releases/v1.1.4/images/01_lap_rap_iso.png)

## Phiên bản hiện hành: v1.1.4 — súng xoay tay
- Xoay tay quay khoảng 1.4 vòng (qua hộp số 4.5:1) để lên đạn, ấn cần đỏ để bắn. Không dùng điện.
- Bắn bằng khí nén: piston Ø18 hành trình 17 mm, đạn Ø7.5 × 13, băng đạn 5 viên.
- 22 chi tiết in (thêm ống lót trục A) + lò xo, 2 O-ring, vít M3. Chi tiết, lắp ráp, BOM: [releases/v1.1.4/README.md](releases/v1.1.4/README.md).
