# Turntable

**Designer:** Hoofie Puppet · **License:** CC BY-NC-SA 4.0 (see the repo's LICENSE.txt) · **Status:** Released

**On the BBS:** [Odds & Ends → Workshop Tools](https://hoofiepuppet.neocities.org/smallprints.html#turntable)

A slow motorised turntable to show off and film your prints. An N20 gear motor turns the platter through a TPU tire, a speed knob sets the pace, and it runs from a USB charger or power bank.

![Kodigo on the turntable](turntable-1.jpg)

## Files

| File | Qty | Material |
|---|---|---|
| turntable_deck.stl | 1 | PLA / PETG |
| turntable_platter.stl | 1 | PLA / PETG |
| turntable_skirt.stl | 1 | PLA / PETG |
| turntable_bottom_cap.stl | 1 | PLA / PETG |
| turntable_motor_clamp.stl | 1 | PLA / PETG |
| turntable_wheel.stl | 1 | PLA / PETG |
| turntable_roller_axle_x4.stl | 4 (the file holds one) | PLA / PETG, 100% infill |
| turntable_tire_TPU.stl | 1 | TPU |
| turntable_feet_TPU_x4.stl | 1 (all four feet in one file) | TPU |
| turntable_build_guide.pdf | - | Step-by-step build guide |

Print settings: 0.2 mm layers, 3 walls, 20% infill (axles 100%), no supports.

## Hardware

- N20 12V 66 RPM gear motor
- 1803BK PWM speed controller with knob
- 5 × 608 bearings
- 2 × M3 heat-set inserts, 6 × M3 × 8 screws, one 9–11 mm washer
- 0.1 µF ceramic capacitor (marked 104)
- Old USB cable, 5V charger (0.5A or more), heat shrink, a small zip tie, glue

## The 104 capacitor

Solder it across the two motor wires: strip a short bit in the middle of each wire, solder one leg to each, then cover the bare spots so they cannot touch. It has no plus or minus. You can also solder it straight across the motor terminals, as the guide shows.

![The 104 capacitor across the two motor wires](turntable-4.jpg)

## Tip

A drop of 4-in-one oil on each bearing helps tremendously. Unplug first and keep oil off the drive tire.

## Inside

![Bearings and drive wheel](turntable-2.jpg)
![Wiring inside the base](turntable-3.jpg)
