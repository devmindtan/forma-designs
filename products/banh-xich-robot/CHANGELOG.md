# CHANGELOG — banh-xich-robot

## [Chưa phát hành]

### 0.5 — 2026-12-10 — bản không camera
Người dùng: làm bản không camera trước, vẫn ESP32-C3 mini (C3 không đọc được OV2640). Quay về thân/tháp của 0.3 (không súng); đầu camera 2 trục lưu `archive/v0.4_dau-camera-2-truc.forma`.

### 0.4 — 2026-12-10 — đầu camera xoay 2 trục
Bỏ nòng súng. Thêm hộp servo SG90 trên nóc tháp (trục x 88), `xoay_ngang` (mâm + tấm đứng mang servo nghiêng + tấm chốt M3), `dau_cam` (hộp OV2640/OV5640, cáp dẹt).
Khay ESP32 dời ra sau nóc. Quét nghiêng ±60°: không chạm. Bản trước: `archive/v0.3_thap-sung.forma`.

### 0.3 — 2026-12-10 — kiểu xe tăng leo địa hình
Người dùng: đầu xe không thò ra, kiểu xe tăng leo được địa hình. Bánh dẫn trước nâng cao (x 128.35, z 35), 3 bánh tì dưới gầm, gầm 16.75, gai 2.5;
thân nằm trong vòng xích, mũi vát; pin lên tháp pháo, ESP32-C3 trên nóc tháp, L298N trong thân. Vòng 36 mắt/bên. Bỏ `dai_motor` (gân ép trên nắp).
Bản trước: `archive/v0.2_khung-hop.forma`.

### 0.2 — 2026-12-10 — khung xe
Thêm `khung`, `dai_motor`, `mat_tren`. Mạch người dùng: ESP32-C3 mini + L298N, pin 2 × 18650. Lắp cả xe: lint 0 (có khối giả motor, pin, mạch).
Bản trước: `archive/v0.1_chi-banh-xich.forma`.

### 0.1 — 2026-12-10 — nháp đầu
Người dùng: xe robot/RC chạy motor, mắt xích rời + chốt, xe ~15 cm; motor chọn giúp → TT vàng.
Tai xích đặt cách lưng 2 mm (chân tai đặc) để răng sao cao tới R17, ăn khớp ~3.3 mm. Mặt bích trên vát 45°.
