# Kuwago V4 (DRAFT: designed, not printed yet)

Homemade 3D printed night vision goggles, now on a Raspberry Pi 3 B+ with a phone power bank.
This replaces V3.6 (Pi Zero), which is superseded. The V3.6 files stay in the parent folder.

![V4 shell render](kuwago-v4-render.jpg)

*A computer render, not a photo.*

**Status:** the shell is drawn and checked on the computer. Nothing is printed or tested yet.
Please wait for the first print test before building from these files.

## What is different from V3.6
- Raspberry Pi 3 B+ with a 3.5" HDMI screen on its GPIO pins and a small U-shaped HDMI bridge.
- Stack loads through the open back; the shell has a taller pocket along the top for the HDMI bridge.
- One button on Pi pins 39 and 40 (jumper leads, nothing soldered to the Pi).
- Idle timer: warning after 30 minutes, then the Pi shuts itself down. Software written, not tested.
- Click-to-focus lens plate and screen frame, five positions 2 mm apart.
- Window for the Pi's LED, split TPU cord grommet with a zip tie inside, face pad frame plus curved cushion.

## STL files (`stl/`)
| File | Material |
|---|---|
| v4-01-body | PETG or PLA |
| v4-02-face | PETG or PLA |
| v4-03-brow-strip | any colour |
| v4-04-camera-bar | PETG or PLA |
| v4-05-screen-frame | PETG or PLA |
| v4-06-lens-plate | PETG or PLA |
| v4-07-lens-ring-x2 | print 2 |
| v4-10-grommet-TPU | TPU |
| v4-11-face-pad-frame | PETG or PLA |
| v4-12-face-cushion | PETG, TPU or PLA; glues to the frame, foam goes on top |

Files are in print orientation. Screws are M3 and M2 in whole millimetres.
Clean any acrylic part with mild soapy water only, never IPA.

Licence: CC BY-NC-SA 4.0.
