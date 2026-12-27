<picture>
  <source media="(prefers-color-scheme: dark)" srcset="kodigo-logo.png">
  <source media="(prefers-color-scheme: light)" srcset="kodigo-logo-dark.png">
  <img alt="Kodigo" src="kodigo-logo-dark.png">
</picture>

# Kodigo — Parts Repository

*Caption and translation glasses for the hard of hearing.*

**Status:** V1 released 2026-12-27, cordless on battery · **Started:** 2026-11-13 · **Designer:** Hoofie Puppet
**License:** (c) 2026 Hoofie Puppet, CC BY-NC-SA 4.0 (see the repo's LICENSE)
**Shopping list:** [bill-of-materials.md](bill-of-materials.md)

![Kodigo concept: the clip-on module on ordinary glasses (left) and on its own printed frame (right)](kodigo-concept.jpg)

*AI-generated concept image, not an actual build.*

## Build it: start here

**[The complete A-to-Z Builder's Guide (PDF)](Kodigo-Complete-Build-Guide.pdf)**: parts list, printing, scoring jig, film, test rig, wiring, inserts, assembly, firmware and app, in one place. It replaces the separate guides below for building V1.

- Videos: [Part 1](https://youtu.be/GRgBixULa-w) · [Part 2, going cordless](https://youtu.be/moO4y76LKJs)

## Older guides (Part 1, USB power)

- **[Build video](https://youtu.be/GRgBixULa-w)**
- **[Simple picture guide (PDF)](Kodigo-Build-Guide-Part1.pdf)** · [text version](Kodigo-Build-Guide-Part1.md)
- STLs: [`stl/kd02/`](stl/kd02/) (module), [`stl/kd05/`](stl/kd05/) (glasses) · Sketch: [`arduino-sketches/kodigo_ble/`](../arduino-sketches/kodigo_ble/)
- Cordless (V1): [`stl/kd03/`](stl/kd03/), a one-piece battery pod that replaces the KD02-D board pod and KD02-E lid. The build guide still shows the old USB pod for those steps.
- Clip-on eye patches: [`stl/kd08/`](stl/kd08/)
- Matte filament only. Glasses fronts in PETG only.

## What it is

Kodigo is an inexpensive, 3D-printed, Google Glass–style heads-up display made specifically to help people who are **hard of hearing (HoH)**. A tiny screen beside your eye shows **live captions** of what people are saying, floating in front of you, so you can look at the person talking and read their words at the same time. It **translates** too: someone speaking Tagalog can show up as English captions, or the other way round.

The same screen also shows build instructions one step at a time, phone notifications and texts, the time and the battery level.

"Kodigo" is Filipino slang for the cheat sheet you sneak into an exam. This one feeds you the words you'd otherwise miss.

It comes in two ways to wear it, with the **same module** for both:

- **Clip-on:** slides onto the arm of your own glasses.
- **Full frame:** a companion 3D-printed glasses frame (clear or no lenses) for people who don't wear glasses.

Both use one shared mounting rail, so a single Kodigo module moves between them.

## Official logo

- **kodigo-logo.png** is the official Kodigo logo: a glasses icon with three text lines in the lens, "KODIGO" in bright HUD green, and the tagline "DIY heads-up display · clip-on or full frame" in light gray. Transparent background, made for dark backgrounds.
- **kodigo-logo-dark.png** is the same logo in dark green and dark gray, for light backgrounds. GitHub picks the right one for your theme automatically.
- The **-2x** files are the same logos enlarged 2x. They're slightly soft because the original is small.
- It was cut from the first concept image (2026-11-13). Always use these files; don't redraw or restyle the logo.

## How it works

```
 [ ESP32-C3 ] --I2C--> [ OLED display ]
                              |  light
                              v
                       [ lens, 40 mm focal length ]   <- makes the text look
                              |                          about 1 m+ away
                              v
                       [ splitter: HUD film ]         <- see-through mirror at 45°
                              |
                              v
                          your eye  (sees the world AND the text)
```

- The screen sits slightly inside the lens's focal length (about 33–38 mm away), so your eye sees a sharp, enlarged image floating at a comfortable distance instead of a blur 3 cm from your face.
- The mirror reverses the picture, so the firmware draws the screen flipped.
- Captions and translation are done on the **phone** (the ESP32 is far too small for speech recognition). The phone sends each finished line to the glasses over Bluetooth.
- **Splitter (no broken glass, by design):** HUD reflective film (static cling, 0.3 mm), either alone in a printed frame gripping all four edges, or on a 1.5 mm clear acrylic piece (1 × 1⅜ in, scored and snapped from a 4 × 4 in sheet). Film side faces the screen and eye. A glass 50/50 cube stays an optional comparison: brightest, but glass, heavier and about ₱825.
- White OLED text reads best through the mirror. Indoors and at the workbench it's clear; bright Philippine sunlight washes it out.

## What it will show

| Feature | Plan |
|---------|------|
| **Live captions** (main feature) | The Kodigo app on the phone turns speech into text (Google speech recognition) and sends each line to the glasses over Bluetooth. Captions scroll, newest line at the bottom. About a second of delay; needs internet. |
| **Translation** (main feature) | One more step on the phone: speech → text → translate → captions, in the language you read best (e.g. Tagalog ↔ English). On/off with a button. |
| Build instructions | **Step mode:** instructions broken into short steps, one per screen (plus a small diagram if it fits). Next / previous with the buttons on the frame, so your hands stay free. Whole PDF pages are unreadable on a screen this small. |
| Notifications and texts | Forwarded from the phone over Bluetooth. |
| Time | From the phone over Bluetooth (or WiFi time). |
| Battery level | Battery voltage read through a 100k/100k divider into the ESP32's ADC. |

Captions and step mode are separate screens; a button switches between them.

## Brightness, colour and readability

| Setting | Plan |
|---------|------|
| Brightness | 256 levels in software (OLED contrast command). Step it with the frame buttons, or automatic with a BH1750 light sensor on the same I2C wires. |
| Text colour | Mono OLEDs come in one colour, chosen when buying: white (reads best through the mirror), green, blue, yellow, or two-tone (yellow status strip over blue). Optional full-colour SSD1351 OLED for any colour in software (red warnings, green "done"). |
| Readability | The text is light added over the view, so it can't block what's behind it. Brighter text looks more solid; a small tinted shade behind the beam splitter makes it stand out. |

## The Kodigo app (our own)

Kodigo gets its own companion app: a **web app**. Open it in the phone's browser and add it to the home screen, and it works like any other app. No app store, and it updates itself. It will be hosted on the workshop BBS.

- Pairs with the glasses over Bluetooth (Web Bluetooth).
- Starts and stops live captions (Web Speech API) and picks the translation languages.
- Sends build instructions to the glasses, one step at a time.
- Sets brightness, auto-brightness and the caption text size.

**Setup guide (iPhone, Android, PC, and your own Kodigo cloud):** [Kodigo-Setup-Guide.pdf](Kodigo-Setup-Guide.pdf) · also on the BBS as `kodigo-setup.html`.

**Kodigo cloud:** Tagalog and Taglish captions on iPhone (Apple's dictation has no Filipino) go through a free Cloudflare worker running Whisper: see [worker/](worker/). About 2–4 s behind, about 210 free minutes a day. English stays on the phone's own faster speech service.

**Status:** first version live on the BBS as `kodigo-app.html` (captions + translation on the phone/PC screen; the glasses link is ready for the firmware).

### Glasses Bluetooth protocol (for the ESP32 firmware)

- Advertised name starts with `Kodigo`.
- Nordic UART Service `6e400001-b5a3-f393-e0a9-e50e24dcca9e`; the app **writes** to RX `6e400002-b5a3-f393-e0a9-e50e24dcca9e` in 20-byte chunks.
- UTF-8 lines ending in `\n`:
  - `C:<text>` a finished caption line (already translated if translation is on). Add as a new line.
  - `P:<text>` the line still being spoken. Replace the bottom line (sent about 3×/second, only when translation is off).
  - `X:` clear the screen.

### Phones

| Phone | How |
|-------|-----|
| Android | Chrome. Works as-is. |
| iPhone | Apple doesn't allow Web Bluetooth in iPhone browsers (Chrome on iPhone runs on Safari's engine, so it has the same limit; Android emulators can't reach the iPhone's Bluetooth or mic). Fix: the free **beacio** app (iOS 26.2+), a Safari Web Extension that adds Web Bluetooth to Safari, so the Kodigo app stays in Safari (enable it under aA → Manage Extensions, then aA → beacio → Allow on Every Website). Backup: the free **Bluefy – Web BLE Browser** app (open the Kodigo app inside it). Skip the paid "WebBLE" browser by GreenParkSoftware (about ₱129 / US$1.99), a different, older app. **To be tested on a real iPhone.** A native iPhone app (Swift: CoreBluetooth + Apple's Speech and Translation frameworks, which can run on-device) only if neither works well; it needs a Mac or cloud build and a US$99/year Apple Developer account to share. |

## Build stages

0. **Kodigo app (done 2026-11-13).** Live captions (iPhone Safari, Android Chrome, PC), Tagalog/Taglish on iPhone via Kodigo cloud, translation (original shown underneath), saved caption log, own-cloud setting, setup guide.
1. **Optics test rig (now).** OLED, lens and beam splitter in a printed holder with adjustable spacing, on the bench. Goal: a sharp, comfortable image. No wearable parts yet.
2. **Electronics on the breadboard.** ESP32-C3 driving the OLED: clock, battery level, then captions from the Kodigo app over Bluetooth (app side already done, see protocol below).
3. **Wearable module.** The housing, battery pod behind the ear, buttons, power switch.
4. **Mounting rail, clip-on adapter and companion frame.**

## Printed parts

| ID | Part | Material | Status | Notes |
|----|------|----------|--------|-------|
| KD-01 | Optics test rig | PETG | Designed v1 (`kd01.py`) | 160 mm rail with mm scale (distance from lens); sliding feet with groove-on-key + one M3 each. Lens holder + C-ring, turntable splitter mount (5° marks around 45°), frames for acrylic or film-only, OLED carriage with provisional 1.3"/0.96" adapters. No supports. |
| KD-02 | Display module | PETG / PLA, matte | Built and working (`kd02.py`) | OLED, lens, splitter (optics box) and ESP32-C3 (pod); slides onto the rail. Latest fixes (fifth box screw, ears, lid posts, 26 mm lens rings, pod screw depth) are checked in CAD, **not yet test-printed**. `_2screw` pod lid fits the older 2-screw pod. C2 / C3 plates move the screen to 34 / 36 mm. |
| KD-03 | Battery pod | PETG | Built and working | One-piece pod: ESP32-C3, 500 mAh cell, USB-C charger board and power switch. Needs the longer arms (+20 mm). Body A, front lid B, cell plate C, rear lid D; 2 x M2 x 8 screws, 2 x M2 nuts. The body prints standing on its rear end, tree supports on the build plate only. Put both nuts in **before** the front lid goes on. |
| KD-04 | Clip-on adapter | PETG / TPU | Not designed | Puts Kodigo rail v1 onto the arm of ordinary glasses. |
| KD-05 | Companion glasses frame | PETG | Rounded version, printed and built (`kd05.py`) | 50-20-140 round panto, open frame, keyhole bridge, top-corner 1.75 mm filament-pin hinges, Kodigo rail on the right arm. Snap-in nose saddle on 2 pegs: narrow/medium/wide × standard/low-bridge. Cat-eye front (`KD05-A_front_cateye_v1.stl`) added, not yet test-printed. |
| KD-06 | Bracelet remote | PETG | Designed v1 (`kd06.py`) | Watch-style case on a standard 20 mm strap: 3 buttons, USB-C, slide switch, LiPo 502030 + TP4056 + ESP32-C3. Lid has a flush recess for a glued, resin-filled two-colour logo chip. |
| KD-07 | Carrying case | PETG / PLA + TPU insert | Designed v2 (`kd07.py`) | Hinged box (1.75 mm filament pin), rubber-band eyelet lugs, TPU foam-style insert with pockets for the folded glasses, bracelet, spare nose pieces, USB-C coil and a placeholder module pocket. 80 x 40 mm resin-filled logo chip on the lid. |
| KD-08 | Clip-on eye patch | PETG | v3 (stronger bottom snap), **v3 not yet test-printed** | Snaps onto the front of a KD-05 lens opening to block one eye. Hook the top over the brow first, then press the bottom in. One per frame shape (round, oval, square, aviator fit either side; cat-eye has a left and a right). |
| JIG | Acrylic scoring jig (shop tool) | PETG / PLA | Designed v1 (`cad/scorejig/score_jig.py`, STLs in `stl/scorejig/`) | Holds a 32 x 1 mm steel ruler at 25 or 35 mm from the sheet edge to score and snap 1.5 mm acrylic into 25 x 35 mm splitter pieces (8 per 4" sheet). Base x1, clamp bar x2, spacer x2. Hardware: 2 x M3 x 16 bolts + 2 x M3 nuts, optional 2 x M3 washers, optional 4 x 4 x 20 mm countersunk wood screws. Guide: `Kodigo-Acrylic-Scoring-Jig-Guide.pdf`. |

## Firmware

| What | Status | Where |
|------|--------|-------|
| Glasses sketch, current (fits the lens view, paced lines) | **v0.5: captions tested 12/28/26** | [`arduino-sketches/kodigo_ble_scroll/`](../arduino-sketches/kodigo_ble_scroll/) |
| Glasses sketch (captions over Bluetooth) | **v0.1: tested on hardware** | [`arduino-sketches/kodigo_ble/`](../arduino-sketches/kodigo_ble/) |
| OLED test sketch (ESP32-C3 SuperMini + 0.96" SSD1306, mirrored for the splitter) | **v0.2.0: tested on hardware 2026-12-22** | [`arduino-sketches/kodigo_oled_test/`](../arduino-sketches/kodigo_oled_test/) |

## Open questions

- Version 1 screen: the 0.96" OLED, chosen after the optics test on 2026-12-22 (the 1.3" test was dropped).
- Mono vs full-colour OLED.
- iPhone: test beacio (and Bluefy as backup) with captions on a real iPhone, including from the home-screen icon.
- Later: a small microphone on the glasses (picks up the person in front of you better than a phone in a pocket).
- Splitter: HUD film alone vs film on acrylic vs (optional) glass cube.
- Kodigo rail v1 (set in KD-05): dovetail 5 → 7 mm wide, 2 mm tall, 40 mm long on the outer right arm, front stop, small snap ridge at the back. KD-02 slides on from the ear end; KD-04 copies it.
