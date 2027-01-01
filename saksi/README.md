# Saksi - Parts Repository

<p align="center"><img src="saksi-logo.png" alt="Saksi logo: a watch with an eye and three amber dots above the word SAKSI, in navy and in black" width="560"></p>

*A pair of 3D-printed devices that sense alcohol vapor and keep a time-stamped record. "Saksi" is Filipino for "witness".*

| Unit | Where | What it reads | Files |
|---|---|---|---|
| **Saksi Pulso** | on the wrist | vapor off the skin | this folder, `stl/` |
| **Saksi Air** | in the car | cabin air | `air/` |

The two are companions: each keeps its own log, and the logs are meant to be merged by time.

**Status:** IN DESIGN - draft 1 case only. **Not built, not tested.** · **Designer:** Hoofie Puppet
**License:** (c) 2026 Hoofie Puppet, CC BY-NC-SA 4.0 (see the repo's LICENSE)
**On the BBS:** [hoofiepuppet.neocities.org/saksi.html](https://hoofiepuppet.neocities.org/saksi.html)

![Saksi concept art](saksi-concept.jpg)

*AI-generated concept art (made by the user), not an actual build.*

## Read this first

- Saksi is **not a breathalyzer** and does not measure blood alcohol (BAC).
- It is **not certified, not proven, and not a legal defense.** A court may give it little weight or none. **Talk to a licensed lawyer where you live before relying on it.**
- A zero reading does not prove there was no smell, or that you are fit to drive.
- Do not drink and drive. Do not handle the device in any way that interferes with an officer; follow their instructions.

## What it is for

"I smell alcohol" is hard to answer after the fact. The idea is a record that is made *at the time*: worn through a shift and the drive home, one line a minute, with a button to mark a moment such as a traffic stop. It aims to give a lawyer one more piece of information. It cannot show what somebody else smelled.

Whether a sensor on the wrist can pick up alcohol through skin with these parts **has not been tested**. That bench test comes first.

## How Pulso should work (plan)

- Hold the button 3 s to turn on, 5 s to turn off; short press marks the moment.
- A small light and a vibration motor show warming up, recording, marked, low battery.
- The log is a plain CSV file. Each line carries a check code chained to the line before, so edits show. Send the latest code to your phone or email after each shift.
- Keep dated calibration checks. Without them a zero means little.

## Saksi Air (plan)

- USB-C powered box for the car, with a vented sensor bay, a mark button and a light. About 70 x 55 x 19 mm.
- Parts in `air/stl/`: base, lid, button cap, light pipe (clear filament), logo chip. `air/saksi_air_case.py` rebuilds them.
- Print in PETG or ASA, not PLA. Base floor down, lid top face down, small parts flange down.
- DFRobot rates the sensor -20 to 50 C in use and 0 to 25 C in storage. A parked car can exceed that, so take it indoors.
- Do not mount it on an airbag cover or where it blocks the view.
- Only the sensor board width and length come from a listing. Measure your parts before printing.

## Combining the logs (plan, not written yet)

Copy each unit's CSV over USB and drop both into one offline web page that checks the codes and merges them by time. A spike in the air with a flat wrist reading suggests a source in the car. It does not prove anyone had not been drinking.

## Design rules (for the firmware, the log viewer and later drafts)

1. Log temperature and humidity in their own columns. Never use them to correct the alcohol number.
2. Show no BAC figure and no "intoxicated" or "OK" verdict, only the raw reading.
3. No spring or pad that presses the Pulso sensor against the skin.
4. Saksi Air makes no breath-alcohol estimate and never locks out or controls a vehicle.

## Pulso printed parts (`stl/`, draft 1)

| Part | Qty | Print |
|---|---|---|
| Saksi_base | 1 | floor down |
| Saksi_tray | 1 | flat |
| Saksi_lid | 1 | outside face down |
| Saksi_logo_chip | 1 | flat; change filament at 1.0 mm for the raised logo |
| Saksi_button_cap | 1 | flange down |
| Saksi_light_pipe | 1 | clear filament, flange down |

About 40 x 41 x 29 mm, 50 mm long with lugs, for a 22 mm strap. **This is a size and layout mock-up.** Only the sensor board outline comes from a listing; other part sizes are placeholders, and the humidity sensor and small boards have no mounts yet.

`saksi_case.py` rebuilds the parts; change the settings at the top.

See [bill-of-materials.md](bill-of-materials.md).
