# kodigo_ble_sleep

The Kodigo logo firmware (as in [`kodigo_ble_logo`](../kodigo_ble_logo/)) plus **auto-sleep** to save battery.

**Status: v0.4, not yet tested on hardware.**

| | [`kodigo_ble_logo`](../kodigo_ble_logo/) (v0.3) | `kodigo_ble_sleep` (v0.4) |
|---|---|---|
| Captions clear after 10 seconds | Yes | Yes |
| After 10 minutes with no captions | Stays on | Screen off, deep sleep |
| To wake | - | Flip the switch off, then on |

Before sleeping, the screen shows "Sleeping... Switch off/on" for 3 seconds. The app cannot wake it. Deep sleep is not a full power cut, so switch off when putting the glasses away.

To change the delay, edit `SLEEP_MIN` near the top of the sketch (minutes, 0 = never sleep). If the board is asleep on USB and the COM port is gone, press reset, or hold BOOT while plugging in.

Board setup, library and wiring are as in [`kodigo_ble`](../kodigo_ble/README.md). Keep only one `.ino` in the sketch folder, or the Arduino IDE will compile both together and fail.

(c) 2026 Hoofie Puppet, CC BY-NC-SA 4.0
