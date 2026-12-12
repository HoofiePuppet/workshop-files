# Presko Pilipino '70 — Parts Repository

<p align="center"><img src="presko-logo.png" alt="Presko Pilipino '70 logo: a navy oval with a chrome rim, a sun with rays behind Presko in white script, a red ribbon reading PILIPINO '70 and the words CAR WINDOW COOLER" width="480"></p>

*A 3D-printed, 1970s-style car-window swamp cooler.*

**Status:** CAD v0.13 designed · waiting for the fan, pump and flow indicator · **Designer:** Hoofie Puppet
**License:** (c) 2026 Hoofie Puppet, CC BY-NC-SA 4.0 (see the repo's LICENSE)
**Illustrated manual (how it works, print settings for every part, wiring, window frame):** [Presko-Pilipino-70-How-It-Works.pdf](Presko-Pilipino-70-How-It-Works.pdf)
**Logo files:** [presko-logo.png](presko-logo.png) · [presko-logo.svg](presko-logo.svg) (text converted to outlines, so it looks the same on any computer)  
**On the BBS:** [hoofiepuppet.neocities.org/presko.html](https://hoofiepuppet.neocities.org/presko.html)

![Presko Pilipino '70, outboard side: a long silver bullet-shaped cooler with a red fill cap on top and the navy and red Presko oval logo chip on the side](presko-outboard.jpg)

## What it is

The old-school evaporative cooler that hung in a car window, made printable for an ordinary maker. A 12 V fan pulls outside air in through the nose, through a wet pad, and the cooled air comes out of the side vent into the car. A small pump in the tank keeps the pad wet, and a paddle-wheel flow indicator on the side shows the water moving.

- **PETG** body and caps, **TPU** gaskets. 19 printed parts, **no supports** on any of them.
- The body prints **standing up, 393 mm tall** (made for a 400 mm-tall printer).
- **One switch on the dash: ON / OFF.** Everything else is automatic. The fan works out on its own when the car is moving (ram air does the job) and turns itself off; it runs when you're slow or stopped. The pump runs whenever the cooler is on.
- A status light in the dash pod: steady = OK, slow blink = water low, fast blink = no flow or empty (the pump stops).
- The electronics live in a box hidden inside the rear bullet. One 3-core lead goes from a cable gland under the tail to the dash pod and a 2 A add-a-fuse in the car's fuse box.
- Water goes in through the red cap on top. You never open the body to fill it.

![Inboard side, facing the car: the side vent with its bezel and the flow indicator in its gauge pod](presko-inboard.jpg)

## Printed parts (`stl/`)

| # | Part | Qty | Material |
|---|---|---|---|
| 01 | Body (tank + air duct) | 1 | PETG |
| 02 | Front cap | 1 | PETG |
| 03 | Rear cap (bullet tail) | 1 | PETG |
| 04 | Side vent bezel | 1 | PETG |
| 05 | Pad cassette | 1 | PETG |
| 06 | Gasket | 2 | TPU 95A |
| 07 | Pump hatch | 1 | PETG |
| 08 | Indicator clamp dog | 3 | PETG |
| 09 | Fill plug | 1 | PETG |
| 10 | Drain plug | 1 | PETG |
| 11 | Control box | 1 | PETG |
| 12 | Control box lid | 1 | PETG |
| 13 | Fan spacer | 4 | PETG |
| 14 | Logo chip (colour change) | 1 | PETG |
| 15 | Front screen retainer | 1 | PETG |
| 16 | Front screen cutting template | 1 | any |
| 17 | Side mesh cutting template | 1 | any |
| 18 | Dash switch pod | 1 | PETG |
| 19 | Dash pod base | 1 | PETG |
| 01a | Fan insert modifiers (slicer helper, not printed) | 1 | n/a |

Print orientation, walls, infill and notes for **every** part are on pages 3–4 of the manual. Short version: PETG at 0.2 mm, 4 walls, 25% gyroid; the body gets 2 walls (2.4 mm wall), 4 top/bottom layers, 10% and no brim (878 g when sliced, so one 1 kg spool is enough; seal the inside with epoxy; optionally load `01a_fan_insert_modifiers_x4.stl` as a slicer modifier, 6 walls and 100% infill, for about 9 g extra around the fan inserts); anything with heat-set inserts gets 5 walls. Don't use PLA: it softens in a parked car.

## Bought parts (main ones)

The full list, with sizes, quantities and search phrases, is in **[bill-of-materials.md](bill-of-materials.md)** (and on pages 3-6 of the manual).

- **Fan:** 120 × 120 × 25 mm (12025), 12 V DC, **ball bearing**, under 0.5 A. Avoid "oil" or "sleeve" bearings: water kills them. Waterproofed with conformal coating on the motor board.
- **Pump:** small 12 V submersible. It must pass the 42 × 44 mm hatch and be under 42 mm tall.
- **Flow indicator:** inline paddle wheel (clear housing, see-through back, fluorescent paddle), 8 mm hose.
- **Cooling pad:** cut to fit the cassette.
- **Metal screens:** stainless or aluminium mesh for the front window and the side vent (templates 16 and 17 give the shape).
- **Electronics:** controller board, 12 → 5 V buck converter, MOSFET drivers, two SS49E hall sensors (flow wheel and fan rotor), water level sensor, MTS-102 ON-OFF toggle, 5 mm LED, 2 A add-a-fuse, 3-core cable, PG7 cable gland, 3-pin waterproof plug.
- **Hardware:** M3 and M4 brass heat-set inserts (M4 only for the fan), M4 stainless nuts for the cap screws, stainless screws, 8 mm ID silicone hose and clamps, O-ring cord.

## Window frame

The cooler hangs on a simple **aluminium frame**: 1" × 1/8" flat bar for the saddle straps and glass hooks, 1" angle for the backbone and the support leg. It's cut, drilled and bent with hand tools, with no welding. The hooks sit over the lowered window glass, and winding the glass up clamps them. The frame shape depends on your own door, so the manual shows a **mock-up only**.

![Mock-up of the aluminium frame: two saddle straps under the body, an angle backbone, two rubber-lined glass hooks and a support leg with a rubber foot](presko-frame-mockup.jpg)

## Status and what's next

This is a solid start, not a finished release. The STLs will change once the real fan, pump, flow indicator and sensors arrive and get measured, and once the frame is fitted to a real car.
