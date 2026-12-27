# Arduino Sketches

Arduino sketches (`.ino` files) from Hoofie Puppet's Workshop live here. Each one has its own folder, `arduino-sketches/<name>/<name>.ino`, with a README: what it does, the board it is for, the parts and pins it expects, and any libraries to install.

| Sketch | Board | What it does | Status |
|--------|-------|--------------|--------|
| [`kodigo_ble`](kodigo_ble/) | ESP32-C3 SuperMini + 0.96" SSD1306 I2C OLED | Kodigo glasses: shows captions from the Kodigo app over Bluetooth | **v0.1: tested on hardware** |
| [`kodigo_ble_small_text`](kodigo_ble_small_text/) | ESP32-C3 SuperMini + 0.96" SSD1306 I2C OLED | Same as `kodigo_ble` with smaller text (6x12, about 18 characters per line instead of 15) | **v0.2: tested on hardware 2026-12-26** |
| [`kodigo_ble_logo`](kodigo_ble_logo/) | ESP32-C3 SuperMini + 0.96" SSD1306 I2C OLED | Smaller text, plus the Kodigo logo screen and auto-clear after 10 seconds | **v0.3: tested on hardware 2026-12-26** |
| [`kodigo_ble_sleep`](kodigo_ble_sleep/) | ESP32-C3 SuperMini + 0.96" SSD1306 I2C OLED | Logo firmware plus auto-sleep after 10 minutes with no captions | **v0.4: not yet tested** |
| [`kodigo_ble_scroll`](kodigo_ble_scroll/) | ESP32-C3 SuperMini + 0.96" SSD1306 I2C OLED | Narrower lines that fit the lens view, paced one line at a time | **v0.5: captions tested 2026-12-28; auto-sleep not yet tested** |
| [`kodigo_oled_test`](kodigo_oled_test/) | ESP32-C3 SuperMini + 0.96" SSD1306 I2C OLED | Scans the I2C bus and shows a mirrored test screen for the Kodigo beam splitter | **v0.2.0: tested on hardware 2026-12-22** |

## What each Kodigo sketch has

Each version includes everything in the one before it.

| Feature | `kodigo_ble` (v0.1) | `kodigo_ble_small_text` (v0.2) | `kodigo_ble_logo` (v0.3) | `kodigo_ble_sleep` (v0.4) |
|---|---|---|---|---|
| Captions from the Kodigo app over Bluetooth | Yes | Yes | Yes | Yes |
| Text size (characters per line) | Larger (about 15) | Smaller (about 18) | Smaller (about 18) | Smaller (about 18) |
| Kodigo logo screen | - | - | Yes | Yes |
| Captions clear after 10 seconds | - | - | Yes | Yes |
| Sleeps after 10 minutes with no captions | - | - | - | Yes |

`kodigo_ble_scroll` (v0.5) has everything in `kodigo_ble_sleep`, with 13 characters per line and paced scrolling. It is the one to use for the glasses.

`kodigo_oled_test` is only for checking the screen wiring and mirroring. It has no Bluetooth or captions.

Part of the workshop BBS: https://hoofiepuppet.neocities.org

License: CC BY-NC-SA 4.0 (same as the other public designs).
