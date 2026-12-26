# kodigo_ble_small_text

The same Kodigo caption firmware as [`kodigo_ble`](../kodigo_ble/), with **smaller text** so more of each line stays in view.

**Status: v0.2, tested on hardware 12/26/26.**

| | [`kodigo_ble`](../kodigo_ble/) (v0.1) | `kodigo_ble_small_text` (v0.2) |
|---|---|---|
| Font | 7x13 | 6x12 |
| Characters per line | about 15 | about 18 |
| Text position | from the top edge | moved down 6 px |
| Lines | 4 | 4 |
| Tested | Yes, 12/22/26 | Yes, 12/26/26 |

Bluetooth, wiring and the app are unchanged. To fine-tune, edit `FONT`, `TOP` or `MARGIN` near the top of the sketch.

Board setup, library and wiring are as in [`kodigo_ble`](../kodigo_ble/README.md). Keep only one `.ino` in the sketch folder, or the Arduino IDE will compile both together and fail.

(c) 2026 Hoofie Puppet, CC BY-NC-SA 4.0
