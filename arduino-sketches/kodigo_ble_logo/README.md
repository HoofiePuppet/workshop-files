# kodigo_ble_logo

The Kodigo caption firmware with smaller text (as in [`kodigo_ble_small_text`](../kodigo_ble_small_text/)), plus the **Kodigo logo** and **auto-clear**.

**Status: v0.3, tested on hardware 12/26/26.**

| | [`kodigo_ble_small_text`](../kodigo_ble_small_text/) (v0.2) | `kodigo_ble_logo` (v0.3) |
|---|---|---|
| Screen with no captions | "KODIGO" in text | Glasses logo and KODIGO, with "Waiting..." or "Connected" |
| After you stop speaking | Captions stay | Clears after 10 seconds, back to the logo |
| Caption text | 6x12, about 18 characters per line | Same |

The logo disappears as soon as captions start, so it takes no caption space. To change the delay, edit `CLEAR_MS` near the top of the sketch (milliseconds, 0 = never clear).

Board setup, library and wiring are as in [`kodigo_ble`](../kodigo_ble/README.md). Keep only one `.ino` in the sketch folder, or the Arduino IDE will compile both together and fail.

(c) 2026 Hoofie Puppet, CC BY-NC-SA 4.0
