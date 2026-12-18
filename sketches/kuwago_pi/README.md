# Kuwago Pi software (live view, shutdown timer)

> **PRE-RELEASE v0.1.0-untested: NOT yet tested on the Pi.**
> Written 2026-12-19. The button, timer and logic were run against a simulated button and camera on a computer, but not on the real Pi, screen or camera. This is an early iteration and will be replaced. Expect to fix small things.

This is Python, not an Arduino sketch. It lives in `sketches/` because this is where the workshop keeps its code.

It is for **Kuwago V4**: Raspberry Pi 3 B+, MPI3508 3.5" screen on the GPIO pins, OV5647 IR camera. It shows the camera as a green night-vision picture, one copy per eye, with a small owl mark on the screen.

## Files
| File | What it is |
|---|---|
| `kuwago.py` | The whole program (camera, green filter, owl mark, button, idle timer). Plain Python 3. |
| `kuwago-install.sh` | Installs the packages, copies `kuwago.py` to `/opt/kuwago/`, creates `kuwago.conf`, starts it at boot. |

## Install
1. Raspberry Pi OS Lite (Bookworm) on the Pi, camera and screen working.
2. Put both files in the same folder on the Pi.
3. `sudo bash kuwago-install.sh`
4. `sudo systemctl start kuwago` (it also starts by itself at every boot).

To change the program: edit `kuwago.py`, copy it to `/opt/kuwago/`, then `sudo systemctl restart kuwago`.

## Button (one 6x6 switch: Pi pin 40 = GPIO21, other leg to pin 39 = GND)
- **Any press:** counts as "still here" and restarts the idle timer.
- **Idle for 30 minutes:** both eyes show "SHUTTING DOWN IN n SECONDS / PRESS THE BUTTON TO STAY ON", counting down from 30. A press cancels it.
- **Hold 3 seconds:** shows "KEEP HOLDING TO SHUT DOWN" with a 3-2-1 count, then shuts the Pi down safely.
- After any shutdown the screen says to unplug the power. The Pi 3 B+ cannot wake from this button, so unplug and plug the power back in to start it again.

## Settings (`/boot/firmware/kuwago.conf`, plain text, editable from any computer)
| Setting | Default | Meaning |
|---|---|---|
| `filter` | green | `green` or `bw` |
| `eye_shift` | 0 | pixels; bigger moves the two pictures apart |
| `rotate` | 0 | 180 if the picture is upside down (the V4 stack is flipped, so you probably want 180) |
| `mirror` | 0 | 1 if left and right are swapped |
| `idle_minutes` | 30 | idle time before the warning (0 = never shut down) |
| `warn_seconds` | 30 | length of the warning countdown |
| `hold_seconds` | 3 | button hold time to shut down |
| `button_pin` | 21 | GPIO number of the button |
| `logo_size` | 44 | owl mark width in pixels |
| `logo_opacity` | 30 | percent, 10 to 50 (the mark cannot be switched off) |
| `logo_inset` | 40 | pixels up from the bottom of each eye; raise it if the lens cuts it off |

## Power note
Use a 5 V 2.5 A or better supply and a short, good cable. With a weak supply `vcgencmd get_throttled` shows something other than `0x0` and the picture can stutter.

Part of the workshop BBS: https://hoofiepuppet.neocities.org

License: CC BY-NC-SA 4.0 (same as the other public designs).
