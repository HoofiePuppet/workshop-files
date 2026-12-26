# kodigo_ble

Kodigo glasses firmware: shows captions sent from the Kodigo app over Bluetooth.

This is the **original version (v0.1, larger 7x13 text)**, tested on hardware. For smaller text with about 18 characters per line, see [`kodigo_ble_small_text`](../kodigo_ble_small_text/) (v0.2, tested 12/26/26).

- Board: ESP32-C3 SuperMini. Arduino IDE: ESP32C3 Dev Module, USB CDC On Boot = Enabled, **esp32 3.3.13** (4.x will not build).
- Library: U8g2.
- Wiring to the 0.96" SSD1306: GND-GND, VCC-3V3, SCL-GPIO9, SDA-GPIO8.
- Power: a wall charger (some computer USB ports cannot supply enough).

(c) 2026 Hoofie Puppet, CC BY-NC-SA 4.0
