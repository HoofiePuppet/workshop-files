# kodigo_ble_scroll

The next step after [`kodigo_ble_sleep`](../kodigo_ble_sleep/): captions stay inside the part of the screen you can see through the lens, and arrive one line at a time.

**Status: v0.5, captions tested on hardware 2026-12-28. Auto-sleep (from v0.4) not yet tested.**

| | [`kodigo_ble_sleep`](../kodigo_ble_sleep/) (v0.4) | `kodigo_ble_scroll` (v0.5) |
|---|---|---|
| Side margins | 9 px (ends of lines cut off in the glasses) | 25 px |
| Characters per line | About 18 | 13 |
| A long burst of words | Jumps all at once | One new line every 0.7 s (0.4 s when 3 or more are waiting) |
| Back to the logo | 10 s after the last words arrive | 10 s after the last line has been shown |

To change the pace, edit `LINE_MS` and `FAST_MS` near the top of the sketch (bigger is slower). If your optics show more or less of the screen, edit `MARGIN`.

Board setup, library and wiring are as in [`kodigo_ble`](../kodigo_ble/README.md). Keep only one `.ino` in the sketch folder.

(c) 2026 Hoofie Puppet, CC BY-NC-SA 4.0
