<picture>
  <source media="(prefers-color-scheme: dark)" srcset="tuka-logo-light.png">
  <source media="(prefers-color-scheme: light)" srcset="tuka-logo.png">
  <img alt="E3 Tuka Apparatus" src="tuka-logo.png" width="240">
</picture>

# E3 Tuka Apparatus

*Tuka* is Filipino for "peck", like a bird: it pecks one hole at a time. **E3** is the Ender 3.

**Status:** Electronics modified and checked, punch head and stripper sized for the real punch, not tested on a real printer yet · **Started:** 2026-11-30 · **Designer:** Hoofie Puppet
**License:** (c) 2026 Hoofie Puppet, CC BY-NC-SA 4.0 (see the repo's LICENSE.txt)
**On the BBS:** [E3 Tuka Apparatus and the MIDI to G-code tool](https://hoofiepuppet.neocities.org/desusi-punch.html)

## What it is

A music-box strip punch built from an original Creality Ender 3. The hotend comes off the carriage for good, a small spring-loaded punch head takes its place, and the printer's own motors move the paper strip under the punch and press one hole at a time. It was made to punch the 120 holes of the music strip for [De-Susi No. 1, Inés](../README.md), so nobody has to do it by hand.

## What's here

- **ines-punch-machine-hookup-guide.pdf** is the 7-page visual build guide: parts and hardware list, taking the hotend off, fooling the thermistor input with a 100 kOhm resistor, bolting the head on, the spring stripper and punch, the bed saddle, the first test strip, and the print settings for every part.
- **tuka-gcode-maker-visual-guide.pdf** is the 4-page visual guide to the MIDI to G-code tool on the BBS: where to measure X ref, Y ref and Z touch, the test strip and trims, Part 1 and Part 2, and what every box means.
- **tuka-logo.png** is the official logo, on a transparent background. **tuka-logo-light.png** is the same logo with off-white lettering for dark backgrounds; GitHub shows it automatically in dark mode. Always use these files; don't redraw or restyle the logo.

The STLs and the MIDI to G-code script will be posted here once the machine has been printed and tested. The punch head and stripper are now sized for the measured punch (4.0 mm shaft, 2.0 mm hole, about 100 mm long).

> **Safety:** this modifies a 3D printer's electronics and moves a sharp punch. Never heat the board's hotend circuit once the hotend is removed, and keep fingers clear of the punch. Build and use at your own risk.
