# Kodigo build guide, Part 1 (glasses, plug-in power)

Video: https://youtu.be/GRgBixULa-w · Picture version: `Kodigo-Build-Guide-Part1.pdf`

**You need:** printed parts, bare ESP32-C3 SuperMini, 0.96" I2C OLED, 25 mm lens (40 mm focal), 35 x 25 mm acrylic with HUD film, 13 M2 x 8 screws, 8 M2 nuts, 4 thin wires, 1.75 mm filament, soldering iron (chisel tip), USB-C cable, wall charger.

1. **Print.** Matte filament, no supports. Glasses fronts: **PETG only**. Lens rings: pick the thickest that drops in.
2. **Load the program** onto the bare board (ESP32C3 Dev Module, USB CDC On Boot: Enabled, esp32 **3.3.13**). Upload `kodigo_ble`.
3. **Hinge the arms** with filament pins. Press the nose piece on.
4. **Trim the splitter:** 2.5 mm of film off each long edge. Mild soapy water only. **Never IPA on acrylic.**
5. **Solder the screen:** 4 wires, 140 mm. Teal GND, yellow 3V3, red SCL, black SDA.
6. **Screen on the plate:** 4 nuts, 4 screws. Snug.
7. **Solder the board:** trim wires to fit first. GND=G, VCC=3.3, SCL=9, SDA=8. Then tin the tip, iron off.
8. **Fill the box:** splitter (film toward your eye), lens, ring, plate, lid, 3 screws.
9. **Slide the pod onto the arm FIRST, then** 2 screws into the box. **Never screw them together off the arm.**
10. **Close the pod:** board in, wires down the middle, 4 nuts, lid, 4 screws. Don't pinch a wire.
11. **Ear sleeves on. Plug into a wall charger.** Open the Kodigo app, connect, talk.

Text upside down? Change `U8G2_MIRROR` to `U8G2_MIRROR_VERTICAL` in the sketch and upload again.

(c) 2026 Hoofie Puppet, CC BY-NC-SA 4.0
