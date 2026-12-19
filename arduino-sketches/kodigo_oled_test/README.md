# Kodigo OLED test sketch

> **PRE-RELEASE v0.1.0-untested: NOT yet tested on hardware.**
> It was written on 2026-12-14 and could not be compiled when it was written. The first hardware test is planned for 2026-12-21. Expect to fix small things. This page will be updated with the result.

A first test for the display: an ESP32-C3 SuperMini and a 0.96" SSD1306 I2C OLED (128 x 64). It scans the I2C bus, then flips every 3 seconds between a text screen and an edges screen. The picture is **mirrored** by default because the OLED is seen through the beam splitter (set `MIRROR = false` to look at the screen directly).

## Wiring (go by the labels printed on the OLED board: GND VCC SCL SDA)

| OLED | ESP32-C3 SuperMini |
|------|--------------------|
| GND | GND |
| VCC | 3V3 (not 5 V) |
| SCL | GPIO 9 |
| SDA | GPIO 8 |

## Arduino IDE setup

1. Boards Manager: install **esp32** by Espressif. Board: **ESP32C3 Dev Module**.
2. Tools: **USB CDC On Boot = Enabled** (so the Serial Monitor works over USB-C).
3. Library Manager: install **U8g2**.
4. Put `kodigo_oled_test.ino` in a folder with the same name, open it, upload, and open the Serial Monitor at 115200 baud.

## If it doesn't work

| Symptom | Try |
|---------|-----|
| Scan finds nothing | Check VCC to 3V3, GND, SDA/SCL not swapped, and the solder joints |
| Scan finds 0x3D | Add `u8g2.setI2CAddress(0x3D * 2);` after `u8g2.begin();` |
| Garbled picture | The chip may be an SH1106 or SSD1315: change the constructor line |
| Upside down or mirrored the wrong way | Change `U8G2_MIRROR` to `U8G2_R2` (or the other way round) |

## Tested on

| Date | Board | OLED | U8g2 | Result |
|------|-------|------|------|--------|
| not yet | ESP32-C3 SuperMini | 0.96" SSD1306 I2C | | planned 2026-12-21 |

(c) 2026 Hoofie Puppet, CC BY-NC-SA 4.0 (see the repo's LICENSE).
