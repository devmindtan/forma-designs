# xe-tang-tan-cong — xe tăng tấn công (cơ chế bắn + nòng súng)

Phát triển từ [`xe-tang-trinh-sat`](../xe-tang-trinh-sat/) v1.2.0: dùng lại khung xích, motor, ESP32-CAM; thêm tháp pháo có nòng và cơ chế bắn.

**Trạng thái:** đã phát hành module súng xoay tay **[v1.0.0](releases/v1.0.0/)**. Tháp pháo và gắn lên xe chưa làm.

- **Firmware:** [devmindtan/xe-tang-robot-firmware](https://github.com/devmindtan/xe-tang-robot-firmware) — máy này: `~/Documents/code/xe-tang-robot-firmware` (dùng chung với xe trinh sát; bản v1.0.0 bắn bằng tay, không cần firmware)

![](releases/v1.0.0/images/01_lap_rap_iso.png)

## Phiên bản hiện hành: v1.0.0 — súng xoay tay
- Xoay tay quay khoảng 1.4 vòng (qua hộp số 4.5:1) để lên đạn, ấn cần đỏ để bắn. Không dùng điện.
- Bắn bằng khí nén: piston Ø18 hành trình 17 mm, đạn Ø7.5 × 13, băng đạn 5 viên.
- 17 chi tiết in + lò xo, 2 O-ring, vít M3. Chi tiết, lắp ráp, BOM: [releases/v1.0.0/README.md](releases/v1.0.0/README.md).
