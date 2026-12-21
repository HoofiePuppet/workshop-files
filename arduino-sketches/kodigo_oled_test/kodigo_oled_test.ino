/*
  Kodigo OLED test  -  ESP32-C3 SuperMini + 0.96" SSD1306 I2C OLED (128 x 64)
  Designer: Hoofie Puppet   License: CC BY-NC-SA 4.0
  STATUS: TESTED ON HARDWARE 12/22/26 (compiled and ran on an ESP32-C3 SuperMini + 0.96" SSD1306).
  In the KD-01 rig the OLED sits with its header pins at the TOP; that mounting needs
  U8G2_MIRROR_VERTICAL (not U8G2_MIRROR) so the picture reads right in the splitter.

  WIRING (wire by the labels printed on the OLED board: GND VCC SCL SDA)
    OLED GND -> C3 GND
    OLED VCC -> C3 3V3     (3.3 V, NOT 5 V)
    OLED SCL -> C3 GPIO 9
    OLED SDA -> C3 GPIO 8

  ARDUINO IDE SETUP (one time)
    1. Boards Manager: install "esp32" by Espressif.
    2. Board: "ESP32C3 Dev Module".
    3. Tools -> USB CDC On Boot: ENABLED  (so the Serial Monitor works over USB-C).
    4. Library Manager: install "U8g2" by oliver.
    5. Serial Monitor at 115200 baud.

  WHAT IT DOES
    1. Scans the I2C bus and prints the address it finds (the OLED is usually 0x3C).
    2. Shows a test screen. In the rig the OLED is seen through the splitter, so the
       picture must be MIRRORED to read correctly. Set MIRROR below:
         true  = mirrored (use this in the KD-01 rig, text reads correctly in the splitter)
         false = normal   (use this to check the screen by looking straight at it)
    3. Every 3 seconds it flips between two screens: a text screen and a fill/border screen
       for checking that the whole display is visible through the lens and splitter.
*/

#include <Arduino.h>
#include <Wire.h>
#include <U8g2lib.h>

// ---------- settings you may change ----------
const bool MIRROR = true;      // true in the optics rig
const uint8_t PIN_SDA = 8;     // ESP32-C3 SuperMini default
const uint8_t PIN_SCL = 9;     // ESP32-C3 SuperMini default
const uint32_t SWITCH_MS = 3000;
// ---------------------------------------------

// 128x64 SSD1306, full buffer, hardware I2C (pins set in Wire.begin below)
U8G2_SSD1306_128X64_NONAME_F_HW_I2C u8g2(U8G2_R0, U8X8_PIN_NONE);

uint8_t foundAddr = 0;

void scanI2C() {
  Serial.println("Scanning I2C...");
  for (uint8_t a = 1; a < 127; a++) {
    Wire.beginTransmission(a);
    if (Wire.endTransmission() == 0) {
      Serial.printf("  found device at 0x%02X\n", a);
      if (foundAddr == 0) foundAddr = a;
    }
  }
  if (foundAddr == 0) {
    Serial.println("  NOTHING FOUND. Check: VCC to 3V3, GND, SDA/SCL not swapped, solder joints.");
  }
}

void screenText() {
  u8g2.clearBuffer();
  u8g2.setFont(u8g2_font_helvB14_tr);
  u8g2.drawStr(0, 16, "KODIGO");
  u8g2.setFont(u8g2_font_6x12_tr);
  u8g2.drawStr(0, 32, "Caption glasses");
  u8g2.drawStr(0, 46, "OLED test OK");
  u8g2.drawStr(0, 60, MIRROR ? "mode: MIRRORED" : "mode: NORMAL");
  u8g2.sendBuffer();
}

void screenFrame() {
  u8g2.clearBuffer();
  u8g2.drawFrame(0, 0, 128, 64);          // outer border: all four edges should be visible
  u8g2.drawFrame(2, 2, 124, 60);
  u8g2.drawLine(0, 0, 127, 63);           // diagonals show the whole area
  u8g2.drawLine(127, 0, 0, 63);
  u8g2.setFont(u8g2_font_6x12_tr);
  u8g2.drawStr(44, 36, "EDGES");
  u8g2.sendBuffer();
}

void setup() {
  Serial.begin(115200);
  delay(1500);                            // give the USB serial time to connect
  Serial.println("\nKodigo OLED test (untested on hardware)");

  Wire.begin(PIN_SDA, PIN_SCL);
  Wire.setClock(400000);
  scanI2C();

  u8g2.begin();                           // library default address 0x3C
  u8g2.setDisplayRotation(MIRROR ? U8G2_MIRROR_VERTICAL : U8G2_R0);
  u8g2.setContrast(255);                  // full brightness for the splitter
}

void loop() {
  static bool showText = true;
  if (showText) screenText(); else screenFrame();
  showText = !showText;
  delay(SWITCH_MS);
}
