// Can tieu li 500 g / 0.1 g — Arduino Nano + HX711 + OLED SSD1306 0.96" I2C + nut TARE.
// Thu vien (Library Manager): "HX711" (Bogdan Necula, bogde), "Adafruit SSD1306", "Adafruit GFX".
// Noi day: HX711 DT -> D2, SCK -> D3, VCC -> 5V, GND -> GND; OLED SDA -> A4, SCL -> A5; nut TARE D4 -> GND.
// Hieu chuan: giu nut TARE khi cap nguon -> lam theo man hinh (bo trong -> bam -> dat qua can 100 g -> bam) -> luu EEPROM.
#include <HX711.h>
#include <Adafruit_SSD1306.h>
#include <EEPROM.h>

const uint8_t PIN_DT = 2, PIN_SCK = 3, PIN_TARE = 4;
const float KHOI_LUONG_CHUAN = 100.0;   // g, vat dung de hieu chuan
const int EEPROM_ADDR = 0;

HX711 cam_bien;
Adafruit_SSD1306 oled(128, 64, &Wire, -1);
float he_so = 2280.0;                   // gia tri tam, se ghi de khi hieu chuan
float hien_thi = 0;

void ve(const char* dong1, const String& dong2) {
  oled.clearDisplay();
  oled.setTextSize(1); oled.setCursor(0, 0); oled.print(dong1);
  oled.setTextSize(2); oled.setCursor(0, 28); oled.print(dong2);
  oled.display();
}

void cho_nha_nut() { while (digitalRead(PIN_TARE) == LOW) delay(10); }
void cho_bam_nut() { while (digitalRead(PIN_TARE) == HIGH) delay(10); delay(30); cho_nha_nut(); }

void hieu_chuan() {
  cho_nha_nut();
  ve("HIEU CHUAN", "Bo trong");  cho_bam_nut();
  cam_bien.set_scale(); cam_bien.tare(20);
  ve("Dat vat chuan", String(KHOI_LUONG_CHUAN, 0) + " g"); cho_bam_nut();
  he_so = cam_bien.get_units(20) / KHOI_LUONG_CHUAN;
  EEPROM.put(EEPROM_ADDR, he_so);
  ve("Da luu", String(he_so, 1));
  delay(1500);
}

void setup() {
  pinMode(PIN_TARE, INPUT_PULLUP);
  oled.begin(SSD1306_SWITCHCAPVCC, 0x3C);
  oled.setTextColor(SSD1306_WHITE);
  cam_bien.begin(PIN_DT, PIN_SCK);
  float luu; EEPROM.get(EEPROM_ADDR, luu);
  if (!isnan(luu) && luu > 1 && luu < 1e6) he_so = luu;
  if (digitalRead(PIN_TARE) == LOW) hieu_chuan();
  cam_bien.set_scale(he_so);
  ve("Dang tare...", ""); cam_bien.tare(20);
}

void loop() {
  if (digitalRead(PIN_TARE) == LOW) { ve("TARE", "0.0 g"); cam_bien.tare(15); cho_nha_nut(); }
  float g = cam_bien.get_units(8);                 // trung binh 8 mau (~0.8 s o 10 SPS)
  hien_thi = (fabs(g - hien_thi) > 0.3) ? g : hien_thi * 0.7 + g * 0.3;   // nhay nhanh khi doi tai, muot khi on dinh
  float so = round(hien_thi * 10) / 10.0;
  if (fabs(so) < 0.1) so = 0;                      // khong hien -0.0
  ve(so > 520 ? "QUA TAI!" : "Can tieu li 500 g", String(so, 1) + " g");
}
