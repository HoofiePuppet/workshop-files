# Kuwago v4.0 (released 30 December 2026)

Homemade 3D printed night vision goggles on a Raspberry Pi 3 B+ with a phone power bank.
"Kuwago" is Filipino for owl. This replaces V3.6 (Pi Zero); those files stay in the parent folder.

![Kuwago v4.0 on the turntable](kuwago-v4-spin.gif)

- **Build video:** https://youtu.be/IcA1pxQUzWY
- **Build guide (PDF):** [Kuwago-Build-Guide-v4.0.pdf](Kuwago-Build-Guide-v4.0.pdf)
- **On the BBS:** https://hoofiepuppet.neocities.org/kuwago.html
- **Pi install script:** [kuwago-v4-install.sh](kuwago-v4-install.sh), run with `sudo bash kuwago-v4-install.sh`

## STL files (`stl/`)
| File | Qty | Material |
|---|---|---|
| v4-01-body, v4-02-face | 1 each | PETG |
| v4-03-brow-strip, kw-12-logo-chip | 1 each | green PETG (chip: filament change) |
| v4-04-camera-bar, v4-05-screen-frame, v4-06-lens-plate | 1 each | PETG |
| v4-07-lens-ring-x2 | 2 | PETG |
| v4-08-button-plunger, v4-09-button-keeper | 1 each | PETG |
| v4-11-face-pad-frame, v4-12-face-cushion | 1 each | PETG |
| v4-13-acrylic-jig | optional | PETG or PLA |
| v4-14-frame-bar-top, v4-15-frame-bar-bottom | 1 each | PETG |
| v4-16-cap-top-TPU | 2 | TPU |
| v4-17-plug-bottom-TPU | 2 | TPU |
| v4-18-sd-plug-TPU | 1 | TPU |
| v4-19-keeper-tool (insertion tool) | 1 | PETG or PLA, not TPU |
| v4-coupon-adapter, v4-coupon-sd | optional test prints | PETG |

v4-10-grommet-TPU is retired (not used in v4.0).


Files are in print orientation, no supports. Screws: 10 x M3 x 6.

## Known issues
- Under-voltage warnings with the right-angle power adapter fitted.
- Runs warm when closed up (74 °C after 23 minutes on the first build).
- Edges of the screen show at the sides through the lenses.
- Filament pin holes print tight: open to 2.2 mm.

Clean acrylic lenses with mild soapy water only, never IPA.

(c) 2026 Hoofie Puppet, CC BY-NC-SA 4.0.
