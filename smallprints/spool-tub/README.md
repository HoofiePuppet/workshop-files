# Spool Tub (1 kg filament storage, see-through window)

**Designer:** Hoofie Puppet · **License:** CC BY-NC-SA 4.0 (see the repo's LICENSE.txt) · **Status:** Released (printed, fitted and working)
**On the BBS:** [Odds & Ends → Workshop Tools](https://hoofiepuppet.neocities.org/smallprints.html#spool-tub)

A round, thin-walled storage tub for **one 1 kg filament spool**, with a **see-through window** cut from an ordinary plastic water jug, so you can see what colour is inside without opening it. It is made to use **as little plastic as possible**: the walls are only **0.6 mm** thick and the floor is **0.4 mm**.

## How much PLA does it use?

**About 105 g of PLA for the whole container.** That is roughly a tenth of one spool for a tub that stores a full one.

| Part | PLA | Print |
|---|---|---|
| Tub body | about 57 g | 1 |
| Lid | about 32 g | 1 |
| Window bezel (the glue-on frame) | about 17 g | 1 |
| **Whole container** | **about 105 g** | |
| Window stencil (optional helper, not part of the container) | about 10 g | 1 |

The weights are worked out from the model volumes (PLA at 1.24 g/cm³), so your slicer may differ by a gram or two. The thin 0.6 mm wall and 0.4 mm floor are what keep the number low.

## What you get

- **Round tub:** 210 mm inside diameter, 80 mm inside height. Fits standard 1 kg spools up to about 205 mm across (including the usual 68–70 mm wide ones).
- **Slip-on lid** with a 10 mm skirt and 0.35 mm of clearance, so it goes on easily. It is a loose fit, which is what the rubber band is for.
- **Peaked window**, 76 mm wide, with a 45° roof so it prints with **no supports** (one small break-away support holds up the very tip of the peak).
- **Glue-on bezel:** a separate curved frame that holds the clear plastic. Keeping the window frame out of the tub wall means the wall stays uniformly thin and does not crack where thick meets thin.
- **Rubber-band grooves** on the lid and on the tub, so one rubber band holds the lid on (see below).
- Outside size about 217 mm across the ridges and 81 mm tall with the lid on.

## Files

| File | Print | Notes |
|---|---|---|
| `spool-tub-body.stl` | 1 | The tub. Print upright. |
| `spool-tub-lid.stl` | 1 | Print upside-down (flat top on the bed), as the file comes. |
| `spool-tub-window-bezel.stl` | 1 | The glue-on window frame. Print standing on its bottom edge, as the file comes. |
| `spool-tub-window-stencil.stl` | 1 (optional) | Stencil for tracing the clear piece. |
| `spool-tub-window-template-1to1.pdf` | optional | The same outline on paper at 1:1, with a 50 mm scale bar. Print at 100%. |
| `spool-tub-label-sleeve.stl` | optional | Glue-on paper label sleeve, about 5.8 g. Print standing on its bottom edge, as the file comes. |

## Optional: label sleeve

PLA, PETG and TPU spools in similar colours look alike through the window, so there is a small glue-on **label sleeve** (about **5.8 g** of PLA): a curved plate, 69 mm wide and 30 mm tall, with a 1 mm slot behind an open front. **The paper slides in from the side,** so the lid can stay on. No window and no clear plastic needed.

- **What goes in:** a paper or card slip about **22 x 60 mm**, written in pencil or marker, or a **9 mm label-maker strip** stuck on a scrap of card (two or three strips fit on one card). Slide it out and put in another to change it. Two small bumps near the open end hold it so it does not slide out when the tub is tipped.
- **Print:** standing on its bottom edge, as the file comes. No supports (the roof over the slot is sloped, so there is no bridge), brim about 5 mm, same settings as the bezel.
- **Glue:** E6000 or similar, after the clear coat, with the glue patch masked. Put it about **57 degrees round from the window, open end facing the window** (about 18 mm of wall is left between them to get a fingernail in), with its bottom edge 24 mm above the tub floor. Test-fit your slip in the dry sleeve before gluing.

## Print settings

Orca Slicer on an Ender 5 Max, 0.4 mm nozzle, PLA, the stock **0.20 mm Standard** profile with the changes below. Other slicers have the same settings under other names.

**Tub body and lid (the thin parts)**
- **Supports: off.** Do not enable them. (The peak has its own break-away support built into the model.)
- **Brim:** 5–8 mm, so the tall thin wall stays down.
- **Wall loops: 1,** with the Arachne wall generator and **Detect thin wall** on. The wall is one 0.6 mm line.
- **Infill: 100%.** Almost everything is a single line; the solid infill only fills the floor, the ridges and the thickened bits.
- **Bottom layers 3, top layers 5.**
- **Seam position: Random.** A straight seam in a 0.6 mm wall is a weak line; random spreads it out.
- **Part cooling fan: 50%** (set both the minimum and maximum fan speed to 50%), with **"Force cooling for overhangs and bridges" ticked** so the window peak still gets full fan. Bring an auxiliary fan down to about 40–50% as well.
- **Thick external bridges: on.** Bridge speed about 20–30 mm/s.
- **Orca warns about a "floating cantilever": ignore it.** It is the 45° roof of the window and nothing needs support.
- A slightly warmer nozzle (+5 °C) helps the layers bond in such a thin wall.

**Window bezel**
- Same profile, **no supports,** 5–8 mm brim, **wall loops 3, infill 100%,** top 5 / bottom 3 layers, seam Random, fan 50% with bridges at 100%.
- Stand it on its bottom edge, curved like the tub wall. Do not lay it flat.

**Stencil:** flat on the bed, 0.2 mm layers, 2–3 walls, no supports.

## Make the see-through window

**What you need:** clear plastic about 0.9 mm thick, from an ordinary **PET water or soda bottle or jug**. The very thick, hard refillable water gallons (often polycarbonate) are harder to flatten and cut; pick a thinner PET bottle, or a flat side panel.

**1. Flatten it.** Cut the jug open and rinse it. Choose the flattest part, away from corners, ribs and the label.
- *Gentle heat (faster, holds better):* dip it in hot tap or kettle-warm water, about 60–70 °C, for 30–60 seconds, or warm it evenly with a hair dryer on low. Dry it, then press it between two flat boards (glass or smooth wood, with paper to protect it) under something heavy until it has cooled, **30–60 minutes.**
- *Weight only:* leave it under a stack of books for **24–48 hours.** It may spring back a bit.
- Do not use an oven, boiling water or a heat gun held close: the plastic goes cloudy and wavy.
- It does **not** need to be perfectly flat, only flat enough that the stencil does not rock. The piece bends to the curve of the tub anyway.

**2. Trace it with the stencil.** Lay the stencil on the flat plastic with the peak at the top. Trace the **inside edge of the hole** with a fine permanent marker. If you do not have a stencil, print the PDF template at **100%** (check the 50 mm bar with a ruler), cut it out and trace around the paper.
- The piece is a rounded house shape, **86.4 × 56.0 mm** with all corners rounded to about 4 mm.
- It is already 1 mm smaller than the bezel pocket on every side, so it drops in with room for glue.

**3. Cut it.** Sharp scissors. Cut just outside your marker line, then trim to it. Round the corners freehand. If it is tight, sand the edge a little rather than cutting more.

**4. Test fit.** Drop it into the bezel pocket (curve it gently). A cardboard or paper copy is a good first test. It should go in with a small gap all round.

## Assembly

1. **Remove the break-away support** inside the window peak before anything else: grab the small 0.5 mm handle inside the tub and rock or push it until its two tiny teeth snap off. It pops out in one piece. Trim any small stub flat with a craft knife.
2. **Seal the parts with clear coat** (next section) *before* you glue, with the glue areas masked off.
3. **Glue the clear piece into the bezel and the bezel onto the tub with E6000 or a similar clear, flexible, waterproof adhesive** (clear neutral-cure silicone also works). Put a thin even bead around the pocket, set the clear piece in, put a thin bead on the bezel's 8 mm rim, then press the bezel onto the tub with the window hole lined up and the peak at the top. Hold it with tape or a rubber band. Use E6000 in a ventilated room and keep it off your skin. Leave it to cure for about **24 hours** before handling, and longer for full strength. Hold the tub by the floor, not by the window wall, while it cures.
4. Put the spool in, put the lid on, and fit the rubber band.

## Clear coat: this is important

PLA is **not moisture-proof,** and a 0.6 mm wall with visible layer lines lets humid air through. **Spray the tub and the lid with a clear coat** (an acrylic or lacquer clear spray works) to seal the layer lines, **inside and outside**, in several light coats and with proper drying time between them. This is what stops damp air creeping in and what keeps a spool dry.

- Mask the glue areas first (the bezel's back rim and the patch on the tub it sits on), because glue holds much better on bare plastic.
- Run a thin bead of adhesive around the outside edge of the bezel after it is glued, so moisture cannot creep in under the frame.
- A coat makes the tub far better at keeping damp out, but it is **not airtight**. For long storage, drop a small desiccant pack in with the spool.

## The rubber band and the grooves

A thin lid that just slips on will not stay put, and a spool falls out the moment you turn the tub on its side. The lid and the tub each have **two pairs of rounded vertical ridges, on opposite sides, 90° away from the window.** Each pair forms a **9 mm wide groove** that runs straight down the side.

Use **one long rubber band** (about 25–30 cm around when relaxed, or a wide loop cut from a bicycle inner tube): across the **top of the lid,** down the **groove on one side,** under the **floor,** and back up the **groove on the other side.** The grooves hold the band exactly where it is, so it cannot slide round the curve, and the lid cannot lift.

The band pulls straight down the sides and does not squeeze the tub in, so it will not distort the thin wall. Keep the tension light: a band you have to stretch hard is too small. Take the band off for long storage, and replace an old, sticky band, which can mark the coating. Keep the tub out of hot sun, since PLA softens at about 55–60 °C.

## Notes

- The earlier versions had the window frame built into the wall and cracked at the frame's side edges. The separate bezel fixed that.
- If your spool is wider than 70 mm or thicker than about 205 mm across, check the inside size first (210 mm across, 80 mm tall).
- Print the stencil and paper template only if you need them. They do not go on the container.
