# robot-nhen — robot nhện 4 chân tự cân bằng

- **Trạng thái:** nháp (chưa phát hành)
- **Firmware:** ~/Documents/code/robot-nhen-firmware (chưa tạo, session khác làm)

Thân tròn Ø110 + nắp vòm, 4 chân xếp chéo kiểu nhện (45°/135°/225°/315°), mỗi chân 3 servo: xoay hông (trục đứng), nâng đùi, gập gối. 4 chân giống hệt nhau.

## Linh kiện (GIẢ ĐỊNH — chưa đo)
- 12 × servo SG90 (bánh răng nhựa) 22.8 × 12.2 × 22.7, kèm còi 1 tay + vít
- ESP32-S3, PCA9685 (16 kênh servo), MPU6050 (cân bằng)
- 2 × pin 18650 + mạch hạ áp 5–6 V 5 A

## Mạch
PCA9685 & MPU6050 nối I2C chung với ESP32 (SDA/SCL); kênh servo PCA9685: chân 1 = 0–2, chân 2 = 3–5, chân 3 = 6–8, chân 4 = 9–11 (xoay, đùi, gối).
