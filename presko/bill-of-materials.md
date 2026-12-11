# Presko Pilipino '70: bill of materials (CAD v0.9)

Every bought part, with its proper name, quantity, what it is for and a search phrase for Lazada or Shopee. "(+n)" means buy that many spares. Prices are rough guesses in pesos. All sizes follow CAD v0.9: measure the fan, pump and flow indicator when they arrive, and adjust the CAD if they differ.

The same list is in the manual (pages 3-6).

## Fan and cooling pad

The air side. Bare 120 mm fan, no louvered housing.

| Part | Qty | What it is for / notes | Search for |
|---|---|---|---|
| 12025 DC fan, 12 V, dual ball bearing (120 x 120 x 25 mm) | 1 (~P280) | Bare square fan, hole spacing 105 mm, under 0.5 A, 2-wire. Ball bearing only (no sleeve/oil bearing, it dies in heat). It is a bare fan, so waterproof it yourself: conformal coating on the motor board, adhesive-lined heat shrink on the soldered wires. Check the depth and hole spacing when it arrives (the 4 fan screws assume 25 mm). | `Quiet 12025 12V 12cm dual ball bearing` |
| Evaporative cooling pad: cellulose honeycomb 'water curtain paper', 5090 type, 5 cm thick | 1 slab (78 x 50 x 5 cm) (~P620 + shipping) | The wet 'sponge'. One slab makes 15 or more pads. Cut a round disc about 144 mm across with the bottom edge cut flat (about 104 mm tall), and trim the thickness to about 40 mm (the cassette has about 44 mm in front of the rear grille). A fine-tooth saw or a bread knife works. 5090 = 5 mm flutes: cools better but pushes back on a small fan. 7090 = 7 mm flutes: easier for the fan, cools a little less. Do NOT use ordinary kitchen sponge: it goes slimy and smells. | `water curtain paper evaporative cooling pad 5090` |
| Spare pad piece (same media) | 1 | Pads get scaled and grubby. Cut a second piece now so you can swap it. |  |

## Water loop

Pump, flow indicator, hose and seals.

| Part | Qty | What it is for / notes | Search for |
|---|---|---|---|
| Mini 12 V DC submersible pump (brushless) | 1 (~P250-450) | Must fit the tank hatch: 42 x 44 mm opening, under 42 mm tall. Look for 'DC 12V mini submersible brushless pump' with an 8 mm outlet barb. Model still to be chosen: check the listing size against the hatch before you buy. | `DC 12V mini brushless submersible water pump 8mm` |
| Inline paddle-wheel flow indicator (clear housing, see-through back, fluorescent paddle) | 1 (~P300-700) | About 80 mm barb tip to barb tip, 8 mm barbs, body about 36 mm round. The back of the case must be clear (see-through) because the UV LED shines in through it, and the paddle should be fluorescent yellow-green so it glows. Glue 2 small neodymium magnets on the paddle so the hall sensor can count it. Measure the real one and adjust the CAD: the pod was drawn around a dummy. | `inline water flow indicator paddle wheel 8mm barb` |
| Silicone hose, 8 mm inside diameter (food grade, clear) | 1 m (~P150) | Pump to flow indicator to the pad manifold. Silicone stays soft in the sun. 8 mm ID x 11-12 mm OD. | `silicone tubing 8mm ID food grade` |
| Hose clamps / pinch clamps for 8-12 mm hose | 4 (+2 spare) (~P60) | One at each hose end. Stainless worm-drive 8-12 mm, or small Oetiker-style ear clamps. | `hose clamp 8-12mm stainless` |
| O-ring cord, 2.5 mm, NBR or silicone | 30 cm (~P60) | Cut and glue into a ring for the fill plug and the drain plug. Round cord stock, not a ready-made O-ring. | `O-ring cord 2.5mm silicone rubber cord` |
| VHB-style double-sided foam tape, 12 mm | 1 roll (~P150) | Sticks the dash pod base to the dash. 3M VHB if you can get it. | `VHB double sided tape 12mm` |

## Electronics

Everything lives in the control box (rear bullet) and the dash pod.

| Part | Qty | What it is for / notes | Search for |
|---|---|---|---|
| Microcontroller: ATtiny85 board or Arduino Nano | 1 (+1 spare) (~P200-280) | Runs the fan PWM, pump, level sensor, hall sensors and LEDs. Nano is easier to flash; ATtiny85 is smaller. | `Arduino Nano CH340 mini USB` |
| 12 V to 5 V buck converter (Mini560 or LM2596 module) | 1 (~P80-150) | Powers the controller from the car's 12 V. Mini560 5 V is the small one. Set 5.0 V with a meter before connecting the controller. | `Mini560 DC-DC buck 5V` |
| Logic-level N-channel MOSFET modules or IRLZ44N / AO3400 | 2 (~P40 each) | One drives the fan (PWM), one drives the pump. Buy the little 'PWM MOSFET trigger switch' boards if you don't want to solder bare parts. | `IRLZ44N logic level MOSFET` |
| SS49E linear hall effect sensor | 2 (+2 spare) (~P15 each) | One reads the flow-wheel magnets, one reads the magnet on the fan rotor (so the fan stays off when ram air spins it). | `SS49E hall sensor` |
| Neodymium magnets, 3 x 1 mm or 3 x 2 mm discs | 6 (~P60 for a pack) | 2 on the flow paddle, 1 on the fan rotor, spares. Epoxy them in and mind the polarity (all the same way). | `neodymium magnet disc 3x2mm` |
| XKC-Y25 non-contact water level sensor (12 V) | 1 (~P150) | Sticks on the OUTSIDE of the tank wall. Tells the controller the water has run low. | `XKC-Y25-V liquid level sensor non contact` |
| UV LED, 5 mm, 395-400 nm | 1 (~P10) | Makes the fluorescent paddle glow so you can see it spin. Glue it with clear 5-minute epoxy to the see-through back of the flow indicator, lens against the glass, and run the wire with the pump wires. Needs its own resistor (about 150 ohm at 5 V). Nothing shines at the people in the car, because the light comes from behind the paddle. | `5mm UV LED 395nm` |
| MTS-102 mini toggle switch, ON-OFF (SPST) | 1 (~P50) | The dash switch in the pod. Metal body, 6 mm hole. | `MTS-102 toggle switch 3 pin` |
| 5 mm LED with chrome jewel ring (12 V or with a resistor) | 1 (~P40) | Dash pilot light next to the switch. Use a 12 V ready-made one or add about 1 k ohm. | `5mm LED chrome bezel holder` |
| Resistor assortment, 1/4 W (150, 220, 330, 1 k, 10 k ohm) | 1 pack (~P120) | LED resistors, pull-downs, MOSFET gate resistors. | `resistor assortment 1/4W` |
| Electrolytic capacitor, 470 uF 25 V | 1 (~P15) | Across the buck input to smooth the car's spikes. | `470uF 25V electrolytic capacitor` |
| Perfboard / stripboard, about 40 x 60 mm | 1 (~P30) | Control box board. Cut to fit the box floor. | `perfboard 4x6cm double sided` |
| Conformal coating spray (acrylic) or clear nail varnish | 1 can (~P250) | For the fan motor board and the control board. Neutral-cure only: never acetic (vinegar-smell) silicone near electronics. | `conformal coating spray acrylic` |

## Wire, plug and fuse

From the car fuse box to the cooler.

| Part | Qty | What it is for / notes | Search for |
|---|---|---|---|
| 3-core cable, 0.75 mm2 (18 AWG), round, UV-rated black, 5-6.5 mm OD | 2.5 m (~P60/m) | Car to cooler lead: +12 V, ground, spare/signal. Must be 5-6.5 mm round to seal in the PG7 gland. Car-grade (not flat ribbon). | `3 core 0.75mm2 cable sheathed black` |
| Hookup wire, silicone, 22 AWG, assorted colours | 1 set (~P150) | Inside the box and pods. Silicone insulation survives the heat and iron. | `silicone wire 22AWG 5 colors` |
| PG7 cable gland, nylon, waterproof | 2 (~P20 each) | One in the box wall. Rated for 3-6.5 mm cable. Spare is for the fan lead. | `PG7 cable gland waterproof` |
| Rubber cable grommets (10 mm top, 8 mm back) | 3 (~P40 for a pack) | 1 x 10 mm top of the box, 2 x 8 mm at the back for the pump and fan wires. | `rubber grommet 8mm 10mm` |
| 3-pin waterproof plug and socket (automotive / M12 style) | 1 pair (~P120) | So you can unplug the cooler without cutting wires. | `3 pin waterproof connector IP67` |
| Add-a-fuse / fuse tap + 2 A fuse (mini or ATO: match your car) | 1 (~P100) | Take it from an ignition-switched fuse slot. Check your car's fuse type first (look at the fuses). Add a ring terminal for a chassis bolt for the ground. | `add a circuit fuse tap mini ATO` |
| Ring terminal, 6 mm hole | 2 (~P30) | Ground to a chassis bolt. | `ring terminal 6mm` |
| Heat shrink, adhesive-lined (3:1), assorted | 1 set (~P150) | On the fan wire joints and the cable ends. Must be the glue-lined kind. | `adhesive lined heat shrink 3:1` |
| Zip ties, UV black, 100 and 150 mm | 1 pack (~P60) | Hose, cable, strain relief. | `UV resistant black cable ties` |
| Solder 0.8 mm (60/40 or lead-free) and flux | you have | Any decent iron is fine. |  |

## Screws, nuts and inserts

Stainless where it can get wet. Buy a spare pack of each screw.

| Part | Qty | What it is for / notes | Search for |
|---|---|---|---|
| Brass heat-set inserts, M4, 5.6 mm hole, 6 mm long (knurled) | 4 (+2) (~P3 each) | 4 in the fan standoffs, in the front plate. Push in hot with your iron tip (an 80 W iron works). | `heat set insert M4 knurled brass` |
| Nut M4, stainless, standard (7 mm across flats, 3.2 mm thick) | 12 (+4) (~P1 each) | Cap-to-body joints: slide each nut into its slot on the end face of the body spigots before the cap goes on. Tape over the slot mouth until the screw is in. | `M4 hex nut stainless 304` |
| Brass heat-set inserts, M3, 4.0 mm hole, 5 mm long (knurled) | 15 (+5) (~P2 each) | 4 box floor + 4 box lid + 5 screen retainer + 2 dash pod. | `heat set insert M3 knurled brass` |
| Screw M4 x 10 mm, countersunk (flat head), stainless A2 | 12 (+4) (~P3 each) | Cap-to-body joints, into the captive nuts in the body (Phillips or Torx). | `M4x10 flat head screw stainless 304` |
| Cup / finishing washer for M4 (countersunk washer), stainless | 12 (+4) (~P3 each) | Sits under each cap screw head. Also called 'cup washer' or 'finishing washer'. | `M4 countersunk finishing washer stainless` |
| Screw M4 x 45 mm, pan head, stainless | 4 (~P5 each) | Fan screws, through the fan and the printed spacers into the standoff inserts. CHECK against the real fan depth. | `M4x45 pan head screw stainless` |
| Screw M3 x 12 mm, countersunk, stainless | 3 (+2) (~P2 each) | Flow-indicator clamp dogs. | `M3x12 flat head screw stainless` |
| Nut M3, stainless (or nylon-lock) | 3 (+2) (~P1 each) | With the clamp-dog screws. | `M3 nut stainless` |
| Screw M3 x 20 mm, pan head, stainless | 2 (+2) (~P2 each) | Control box mounting, front pair, from under the cap into the floor inserts. | `M3x20 pan head screw stainless` |
| Screw M3 x 16 mm, pan head, stainless | 2 (+2) (~P2 each) | Control box mounting, back pair. | `M3x16 pan head screw stainless` |
| Washer M3, stainless | 4 (+4) (~P1 each) | Under the four box-mounting screws. | `M3 flat washer stainless` |
| Screw M3 x 8 mm, pan head, stainless | 4 (+2) (~P2 each) | Control box lid. | `M3x8 pan head screw stainless` |
| Screw M3 x 10 mm, flat (countersunk) head, stainless | 5 (+2) (~P2 each) | Front screen retainer. | `M3x10 flat head screw stainless` |
| Screw M3 x 8 mm, flat (countersunk) head, stainless | 2 (+2) (~P2 each) | Dash pod base, from underneath. | `M3x8 flat head screw stainless` |

## Mesh, glue and sealants

Screens, gaskets and the leak-proof bits.

| Part | Qty | What it is for / notes | Search for |
|---|---|---|---|
| Stainless steel mesh, fine woven (insect screen / speaker grille), about 0.4-0.5 mm thick | 2 pieces, about 200 x 200 mm (~P150) | Front screen (template 16) and the 191 x 42 mm side vent (template 17). Stainless is best; aluminium insect screen also works. Fine enough to stop bugs, open enough for air. Cut with tin snips. | `stainless steel mesh 40 mesh woven` |
| Lid seal cord for the control box groove | 1 m | Use leftover TPU filament printed as a cord, or round 2 mm silicone cord. It squashes into the lid groove as the seal. |  |
| 2-part epoxy, 5-minute (clear) | 1 (~P80) | Glues the mesh to the bezel land, magnets, fixed leaks. AB glue. | `epoxy AB glue 5 minutes clear` |
| Super glue (CA), medium + accelerator spray | 1 + 1 (~P100) | Chip glue, O-ring cord joins, quick tacks. Not for the mesh. | `CA glue accelerator spray` |
| Neutral-cure silicone sealant (clear, NOT acetic) | 1 tube (~P180) | Waterproofing around the fan and the odd gap. Label must say 'neutral cure' or 'for electronics' / aquarium safe. | `neutral cure silicone sealant clear` |

## Filament

PETG for everything that sits in the sun, TPU for the gaskets.

| Part | Qty | What it is for / notes | Search for |
|---|---|---|---|
| PETG filament, metallic silver, 1.75 mm | 3 x 1 kg (~P1,040/kg) | Body, caps, box and pods. Buy the same batch or all 3 at once (the colour varies between batches). Metallic Silver Aec9500 on Lazada was judged OK. | `Metallic PETG filament silver 1.75mm 1kg` |
| PETG for the logo chip: navy, red and white (small amounts) | 3 x short pieces | Chip colours: navy first, then silver, red and white. A few metres each. Use leftovers or buy small spools. | `PETG filament 1.75 navy blue red white` |
| TPU 95A filament, 1.75 mm | 1 x 250-500 g (~P700) | The 2 gaskets and the lid cord. | `TPU 95A filament 1.75mm 500g` |

## Aluminium window frame

Hardware store (bakal / aluminum shop) job. Details on the Window frame page.

| Part | Qty | What it is for / notes | Search for |
|---|---|---|---|
| Aluminium flat bar, 25 x 3 mm (1" x 1/8"), alloy 6063 | about 2 m (~P300-500) | Saddle straps and the backbone. Ask the aluminium/glass shop for 'flat bar 1 x 1/8'. | `aluminium flat bar 25x3mm` |
| Aluminium angle, 25 x 25 x 3 mm (1" x 1" x 1/8") | about 1 m (~P300) | Backbone angle and the glass hooks. | `aluminium angle bar 25x25x3` |
| Stainless bolts M5 or M6 x 25-40 mm, with nylon-lock nuts and washers | 8 (+4) (~P150) | Frame joints. Nyloc nuts so vibration does not loosen them. | `M6 bolt stainless nylon lock nut set` |
| Rubber / TPU pads, soft, about 10 mm thick | 4 + 1 foot (~P80) | Where the frame touches the glass and paint. Stick-on rubber feet or TPU printed pads. The support leg gets a rubber foot. | `rubber bumper pads self adhesive` |

Licence: CC BY-NC-SA 4.0.
