"""
Kodigo KD-02 wearable module - parametric CadQuery model (v1).
Designer: Hoofie Puppet. License CC BY-NC-SA 4.0.

Print: matte filament only; PLA and PETG parts can be mixed. The glasses fronts (KD-05 A) are PETG ONLY (PLA may snap).

Wear coordinates, same as KD-05 (mm): X = +wearer's right, Y = up, Z = toward the ears.
Frame front face at Z = 0; right pupil about (32, 0, +16).
Light path: OLED -> -X -> lens -> splitter -> +Z into the eye.
"""
import math, os, sys
import cadquery as cq

SIG, SIG_DEPTH = "HP-KD02-26", 0.4

# ---- optics (from the KD-01 test) ----
X_SPLIT = 38.0          # splitter centre (a little right of the pupil)
LENS_TO_SPLIT = 22.0    # rig used 25; does not affect focus, shortens the module
LENS_TO_SCREEN = 35.0   # tested
X_LENS = X_SPLIT + LENS_TO_SPLIT
X_SCREEN = X_LENS + LENS_TO_SCREEN      # front face of the OLED glass
YA, ZA = 2.0, -16.5     # optical axis

LENS_POCKET_D, LENS_APERTURE, LENS_POCKET_T, LIP = 25.6, 23.0, 4.5, 1.5
PIECE_L, PIECE_H, PIECE_T = 35.0, 25.0, 1.5

# ---- 0.96" OLED (same numbers as KD-01 J2) ----
O_HOLE_Y, O_ZT, O_ZB = 11.1, 9.0, -12.9
GLASS_T, PCB_T, STANDOFF, PLATE_T = 1.5, 1.6, 3.5, 2.4

# ---- optics body ----
IN_HALF, WALL = 13.5, 2.5                 # inside / wall, across Z
OUT_HALF = IN_HALF + WALL
Y_IN0, Y_IN1 = YA - 15.2, YA + 13.0       # inside floor / lid underside
FLOOR, LID = 2.0, 2.4
Y0, Y1 = Y_IN0 - FLOOR, Y_IN1             # body bottom / top rim
X_A0 = 22.0
X_CH0 = X_LENS - LENS_POCKET_T / 2 - LIP  # where the closed chamber starts
X_END_IN = 109.5
X_A1 = X_END_IN + 2.0
PILOT, M2CLR = 2.0, 2.4
NUT_AF, NUT_DEPTH = 4.3, 1.2   # M2 nut pocket in the back of the OLED plate (nut is 4.0 AF x 1.6)

# ---- rail v1 (copied from KD-05) ----
ARM_X1 = 65.5 + 2.0
RAIL_Z0, RAIL_Z1, YR = 16.0, 56.0, 16.5
C3_W, C3_L = 18.0, 22.8

def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))

def cyl(axis, p0, d, length):
    dirs = {"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}
    return cq.Workplane().add(cq.Solid.makeCylinder(d / 2, length, cq.Vector(*p0), cq.Vector(*dirs[axis])))

def mark(origin, xdir, normal, size=2.4, txt=SIG):
    n = cq.Vector(*normal)
    o = cq.Vector(*origin) - n * SIG_DEPTH
    pl = cq.Plane(origin=o.toTuple(), xDir=xdir, normal=normal)
    return cq.Workplane(pl).text(txt, size, SIG_DEPTH + 0.01, kind="bold", halign="center", valign="center")

# lid/flange screw pillars: (x, side) ; side = +1 eye side (+Z), -1 far side
PILLARS = [(76.5, 1), (90.0, 1), (68.0, -1), (107.0, -1), (107.0, 1)]   # last: screen-end corner that lifted
def pillar_z(s):
    return ZA + s * (IN_HALF + 0.2)

WIRE_X0, WIRE_X1 = 80.5, 86.0             # where the wires drop into the body
BOSS_R = 2.7        # round ear around every box/lid screw: 1.5 wall round a 2.4 hole; eye side stops 0.1 short of the frame
WIRE_OVER = 1.2     # relief in the lid underside so the wires can cross the top of the OLED plate

def screw_bosses(part, y0, y1):
    """Added after the edge rounding, so no bevel can cut into a screw hole."""
    for x, s in PILLARS:
        part = part.union(cyl("y", (x, y0, pillar_z(s)), 2 * BOSS_R, y1 - y0))
    return part

def splitter_slot(y0, y1):
    s = box(-(PIECE_L + 0.6) / 2, (PIECE_L + 0.6) / 2, y0, y1, -(PIECE_T + 0.3) / 2, (PIECE_T + 0.3) / 2)
    return s.rotate((0, 0, 0), (0, 1, 0), 45).translate((X_SPLIT, 0, ZA))

# ---- final edge rounding: each envelope is intersected with its part, so fits and insides never change ----
def box_env():
    """Outside of optics body + lid. Upright corners radiused; bed faces (floor, lid top) bevelled."""
    e = box(X_A0, X_A1, Y0, Y1 + LID, ZA - OUT_HALF, ZA + OUT_HALF).edges("|Y").fillet(3.0)
    return e.faces(">Y or <Y").edges().chamfer(1.2)

def pod_env():
    b = box(POD_X0, POD_X1, POD_Y0, POD_Y1, RAIL_Z0, 55.0).edges("|X").fillet(2.5)
    b = b.faces("<X").edges().chamfer(0.8)                                   # bed face
    neck = box(POD_X0, POD_X1, FL_Y0, NK_Y1, -0.6, 22.0).edges("|X and >Y and <Z").fillet(1.5)
    fl = box(71.0, 94.0, FL_Y0, NK_Y1, ZA - 2.0, 1.5).edges("|Y").fillet(3.0).faces(">Y").edges().fillet(1.5)
    return b.union(neck).union(fl)

def body():
    za0, za1 = ZA - OUT_HALF, ZA + OUT_HALF
    b = box(X_A0, X_A1, Y0, Y_IN0, za0, za1)                          # floor
    b = b.union(box(X_CH0, X_A1, Y0, Y1, za0, za1))                   # chamber block
    b = b.cut(box(X_CH0 + LIP, X_END_IN, Y_IN0, Y1 + 1, ZA - IN_HALF, ZA + IN_HALF))
    # lens: drops in from the top; front lip with round window, back lip, U pocket
    lx0, lx1 = X_LENS - LENS_POCKET_T / 2, X_LENS + LENS_POCKET_T / 2
    web = box(lx1, lx1 + LIP, Y_IN0, YA + 4, ZA - IN_HALF, ZA + IN_HALF)
    b = b.union(web)
    b = b.union(box(lx0, lx1, Y_IN0, YA + 4, ZA - IN_HALF, ZA + IN_HALF))
    pocket = cyl("x", (lx0, YA, ZA), LENS_POCKET_D, LENS_POCKET_T).union(
        box(lx0, lx1, YA, Y1 + 1, ZA - LENS_POCKET_D / 2, ZA + LENS_POCKET_D / 2))
    b = b.cut(pocket)
    for x in (X_CH0 - 1, lx1 - 0.01):
        win = cyl("x", (x, YA, ZA), LENS_APERTURE, LIP + 1.02).union(
            box(x, x + LIP + 1.02, YA, Y1 + 1, ZA - LENS_APERTURE / 2, ZA + LENS_APERTURE / 2))
        b = b.cut(win)
    # OLED plate grooves (slides in from the top)
    px = X_SCREEN + GLASS_T + PCB_T + STANDOFF
    b = b.cut(box(px - 0.2, px + PLATE_T + 0.2, Y_IN0, Y1 + 1, ZA - IN_HALF - 1.3, ZA + IN_HALF + 1.3))
    # splitter pad + 45 deg slot
    top_of_pad = YA - PIECE_H / 2 - 0.15 + 2.0
    pad = box(-(PIECE_L + 5) / 2, (PIECE_L + 5) / 2, Y_IN0 - 0.01, top_of_pad, -3, 3).rotate(
        (0, 0, 0), (0, 1, 0), 45).translate((X_SPLIT, 0, ZA))
    b = b.union(pad)
    b = b.cut(splitter_slot(top_of_pad - 2.0, top_of_pad + 1))
    # screw pillars
    for x, s in PILLARS:
        z = pillar_z(s)
        zz = sorted([ZA + s * (IN_HALF - 2.3), ZA + s * OUT_HALF])     # stays out of the light path
        b = b.union(box(x - 2.5, x + 2.5, Y_IN0, Y1, zz[0], zz[1]))
        b = b.cut(cyl("y", (x, Y1 - 9, z), PILOT, 10))
    # wire drop notch in the eye-side wall, top edge
    b = b.cut(box(WIRE_X0, WIRE_X1, Y1 - 3.0, Y1 + 1, ZA + IN_HALF - 1, ZA + OUT_HALF + 1))
    b = b.cut(mark((88, Y_IN0, ZA), (1, 0, 0), (0, 1, 0), 3.0))
    b = screw_bosses(b.intersect(box_env()), Y0, Y1)
    for x, sd in PILLARS:
        b = b.cut(cyl("y", (x, Y1 - 9, pillar_z(sd)), PILOT, 10))
    return b

def body_lid():
    za0, za1 = ZA - OUT_HALF, ZA + OUT_HALF
    l = box(X_A0, X_A1, Y1, Y1 + LID, za0, za1)
    bot_of_pad = YA + PIECE_H / 2 + 0.15 - 2.0
    pad = box(-(PIECE_L + 5) / 2, (PIECE_L + 5) / 2, bot_of_pad, Y1 + 0.01, -3, 3).rotate(
        (0, 0, 0), (0, 1, 0), 45).translate((X_SPLIT, 0, ZA))
    l = l.union(pad)
    l = l.cut(splitter_slot(bot_of_pad - 1, bot_of_pad + 2.5))      # room for a 25.4 mm (1 in) tall piece
    for x, s in PILLARS:
        l = l.cut(cyl("y", (x, Y1 - 1, pillar_z(s)), M2CLR, LID + 2))
    l = l.cut(box(WIRE_X0, WIRE_X1, Y1 - 1, Y1 + LID + 1, ZA + IN_HALF - 3, za1 + 1))   # open notch
    px = X_SCREEN + GLASS_T + PCB_T + STANDOFF
    l = l.cut(box(px - 3.0, px + PLATE_T + 3.0, Y1 - 1, Y1 + WIRE_OVER, ZA - 7.0, ZA + 9.0))  # wires over the plate
    l = screw_bosses(l.intersect(box_env()), Y1, Y1 + LID)
    for x, sd in PILLARS:
        l = l.cut(cyl("y", (x, Y1 - 1, pillar_z(sd)), M2CLR, LID + 2))
    return l

def oled_plate(standoff=STANDOFF):
    """Board screws to this; it slides into the body grooves. standoff sets the screen distance."""
    px = X_SCREEN + GLASS_T + PCB_T + STANDOFF          # groove position (fixed)
    half = IN_HALF + 1.1
    p = box(px, px + PLATE_T, Y_IN0 + 0.2, Y1 - 0.1, ZA - half, ZA + half)
    for z in (-O_HOLE_Y, O_HOLE_Y):
        for y in (O_ZT, O_ZB):
            p = p.union(cyl("x", (px - standoff, YA + y, ZA + z), 4.7, standoff + 0.01))
            flare = cq.Solid.makeCone(4.7 / 2, 6.0 / 2, 1.4, cq.Vector(px - 1.39, YA + y, ZA + z), cq.Vector(1, 0, 0))
            side = box(px - 3, px + 1, Y0, Y1, ZA - IN_HALF + 0.02, ZA + IN_HALF - 0.02)   # stay inside the walls
            p = p.union(cq.Workplane().add(flare).intersect(side))
    p = p.cut(box(px - standoff - 1, px + PLATE_T + 1, Y0 - 5, Y_IN0 + 0.2, ZA - half, ZA + half))   # clear the floor
    p = p.cut(box(px - standoff - 1, px - standoff + 2.2, YA + 7.1, YA + 11.1, ZA - 9.0, ZA + 9.0))  # header housing
    for z in (-O_HOLE_Y, O_HOLE_Y):
        for y in (O_ZT, O_ZB):
            p = p.cut(cyl("x", (px - standoff - 1, YA + y, ZA + z), M2CLR, standoff + PLATE_T + 2))
            r = NUT_AF / math.sqrt(3)            # hex pocket, corners toward +/-Z, so the nut can't spin
            pts = [(YA + y + r * math.sin(math.radians(a)), ZA + z + r * math.cos(math.radians(a))) for a in range(0, 360, 60)]
            p = p.cut(cq.Workplane("YZ", origin=(px + PLATE_T - NUT_DEPTH, 0, 0)).polyline(pts).close().extrude(NUT_DEPTH + 0.1))
    p = p.cut(box(px - 0.5, px + PLATE_T + 1, YA + 6.8, YA + 11.4, ZA - 8.5, ZA + 8.5))  # header pins
    p = p.cut(mark((px + PLATE_T, YA - 3, ZA), (0, 0, -1), (1, 0, 0)))
    return p

# ---- C3 pod + rail slider + neck ----
POD_X0, POD_FLOOR, POD_X1 = ARM_X1 + 0.3, ARM_X1 + 4.1, ARM_X1 + 10.3
POD_Y0, POD_Y1 = YR - 11.2, YR + 11.2
CAV_Z0, CAV_Z1 = 18.5, 43.5
NK_Y0, NK_Y1 = Y1 + LID - 1.0, POD_Y1
FL_Y0, FL_Y1 = Y1 + LID, Y1 + LID + 2.4
LID_CLR = 2.6                              # pod lid holes; 2.4 printed tight
POD_SCREWS = [(YR - 8.6, 50.0), (YR + 8.6, 50.0)]
# second pair of lid screws (front end of the pod), on round ears outside the C3 pocket
EAR_SCREWS = [(YR - 12.8, 19.4), (YR + 12.8, 19.4)]
def pod_ear(y, x0, x1):
    s = 1 if y > YR else -1
    y0, y1 = sorted([YR + s * 9.8, YR + s * 16.0])
    return box(x0, x1, y0, y1, 16.0, 22.8).edges("|X and " + (">Y" if s > 0 else "<Y")).fillet(2.0)
FL_Z1 = 3.4                                # outer edge of the wire side rail

RAIL_HALF0, RAIL_HALF1 = 2.5, 3.5         # rail v1 dovetail: 5 wide at the arm, 7 at the top, 2 high
GROOVE_CLR, GROOVE_DEPTH = 0.25, 2.5      # same as test piece T3 (fit chosen on the printer)

def groove(side_clr, depth, z0, length):
    """Cutter for the rail groove, with a bevelled mouth so first-layer squash doesn't pinch the rail."""
    w0, w1 = RAIL_HALF0 + side_clr, RAIL_HALF1 + side_clr + (depth - 2.0) * 0.5
    def trap(x0, h0, x1, h1):
        pts = [(x0, YR - h0), (x0, YR + h0), (x1, YR + h1), (x1, YR - h1)]
        return cq.Workplane("XY", origin=(0, 0, z0)).polyline(pts).close().extrude(length)
    return trap(ARM_X1, w0, ARM_X1 + depth, w1).union(trap(POD_X0 - 0.01, w0 + 0.4, POD_X0 + 0.4, w0))

def pod():
    p = box(POD_X0, POD_X1, POD_Y0, POD_Y1, RAIL_Z0, CAV_Z1 + 2)
    p = p.union(box(POD_X0, POD_X1, YR - 11.2, YR + 11.2, CAV_Z1 + 1.9, 55.0))     # tail (rail + lid screws)
    # neck forward, outboard of the hinge and the rail stop
    p = p.union(box(POD_FLOOR - 0.1, POD_X1, FL_Y0, NK_Y1, -0.5, RAIL_Z0 + 0.1))
    # flange on top of the body lid; kept outboard of the arm and rail stop (X >= 71) so the pod can slide on
    p = p.union(box(71.0, 94.0, FL_Y0, NK_Y1, ZA - 2.0, 1.5))
    p = p.union(box(POD_FLOOR - 0.1, POD_X1, FL_Y0, NK_Y1, -0.6, 0.1))
    for x, sd in PILLARS[:2]:
        p = p.cut(cyl("y", (x, FL_Y0 - 1, pillar_z(sd)), M2CLR, 12))
        p = p.cut(cyl("y", (x, FL_Y0 + 1.2, pillar_z(sd)), 4.4, 30))             # head sunk low: M2 x 8 bites 4.4 mm into the box (was 3.6)
    # C3 cavity (open to +X)
    p = p.cut(box(POD_FLOOR, POD_X1 + 1, YR - C3_W / 2 - 0.3, YR + C3_W / 2 + 0.3, CAV_Z0, CAV_Z1))
    # USB-C: opening for the port, then room for the cable's plastic plug
    p = p.cut(box(POD_FLOOR + 0.3, POD_FLOOR + 5.0, YR - 5.0, YR + 5.0, CAV_Z1 - 0.5, CAV_Z1 + 2.1))
    p = p.cut(box(ARM_X1 + 3.2, POD_X1 + 1, YR - 6.6, YR + 6.6, CAV_Z1 + 1.9, 56))
    # lay-in wires: cavity -> neck -> across the flange to the drop point
    p = p.cut(box(POD_FLOOR + 0.6, POD_X1 + 1, YR - 3.0, YR + 7.0, -0.2, CAV_Z0 + 0.1))
    # flange wire path runs BESIDE the X=76.5 screw (never across it), then drops into the lid notch.
    # Fully OPEN (no bridge or rail): soldered wires lift straight out, so the pod can be swapped.
    p = p.cut(box(POD_X1 - 0.5, WIRE_X1, FL_Y0 - 0.1, NK_Y1 + 1, -0.4, 3.0))
    p = p.cut(box(WIRE_X0, WIRE_X1, FL_Y0 - 1, FL_Y0 + 6, ZA + IN_HALF - 3, 2.2))
    # battery wires out the back (open slot, covered by the lid)
    p = p.cut(box(POD_X1 - 2.5, POD_X1 + 1, YR - 9.8, YR - 7.4, CAV_Z1 - 0.5, 47.0))
    # dovetail groove (rail v1), gap set from the test pieces, open both ends
    p = p.cut(groove(GROOVE_CLR, GROOVE_DEPTH, RAIL_Z0 - 1, 45))
    # detent pocket for the rail bump
    p = p.cut(box(ARM_X1 + 2.0, ARM_X1 + 2.85, YR - 2.9, YR + 2.9, RAIL_Z1 - 3.8, RAIL_Z1 - 2.4))
    for y, z in POD_SCREWS:
        p = p.cut(cyl("x", (POD_X1 - 7.0, y, z), M2CLR, 9))        # clearance: threading into plastic split the pod
        side = 1 if y > YR else -1                                  # M2 nut slides in from the side face
        ys = sorted([y - side * NUT_AF / math.sqrt(3), side * (POD_Y1 - YR + 1) + YR])
        p = p.cut(box(POD_X1 - 5.2, POD_X1 - 3.3, ys[0], ys[1], z - NUT_AF / 2, z + NUT_AF / 2))
    p = p.cut(mark((POD_FLOOR, YR, 31), (0, 0, 1), (1, 0, 0), 2.6))
    p = p.intersect(pod_env())
    for y, z in EAR_SCREWS:
        side = 1 if y > YR else -1
        p = p.union(pod_ear(y, POD_X0, POD_X1))
        p = p.cut(cyl("x", (POD_X1 - 7.0, y, z), M2CLR, 9))
        ys = sorted([y - side * NUT_AF / math.sqrt(3), YR + side * 17.0])   # nut slides in from the ear's side
        p = p.cut(box(POD_X1 - 5.2, POD_X1 - 3.3, ys[0], ys[1], z - NUT_AF / 2, z + NUT_AF / 2))
    return p

def board_posts():
    """Posts on the inside of the pod lid that hold the C3 on the floor (it used to lift and slide).
    Press points: two bottom corners (which also stop the board sliding when the plug goes in) and the
    USB-C shell. Nothing touches the BOOT/RST buttons or the wire run down the middle."""
    f = POD_FLOOR
    p = box(f + 4.4, POD_X1 + 0.1, YR - 3.0, YR + 3.0, CAV_Z1 - 5.5, CAV_Z1 - 1.5)      # on the USB shell
    for y0, y1 in ((YR - 9.0, YR - 7.2), (YR + 7.2, YR + 9.0)):
        p = p.union(box(f + 0.3, POD_X1 + 0.1, y0, y1, CAV_Z0 + 0.3, CAV_Z1 - 23.0))     # end stop
        p = p.union(box(f + 1.5, POD_X1 + 0.1, y0, y1, CAV_Z1 - 23.1, CAV_Z1 - 20.0))    # on the PCB
    return p

def pod_lid(ears=True):
    l = box(POD_X1, POD_X1 + 1.8, POD_Y0, POD_Y1, 2.0, 55.0)
    for y, z in POD_SCREWS:
        l = l.cut(cyl("x", (POD_X1 - 1, y, z), LID_CLR, 4))
    l = l.union(box(POD_X1 - 1.2, POD_X1 + 0.1, YR - 2.8, YR + 6.8, 4.5, 6.5))   # locating tongue
    l = l.cut(box(POD_X1 - 1, POD_X1 + 3, FL_Y0 - 0.4, FL_Y0 + 4.0, 1.5, FL_Z1 + 0.4))   # clears the wire rail
    # reserved: mic hole position (V2) as a shallow dimple
    l = l.cut(cyl("x", (POD_X1 + 1.0, YR - 6, 22), 2.0, 1))
    env = box(POD_X1 - 2, POD_X1 + 1.8, POD_Y0, POD_Y1, 2.0, 55.0).edges("|X").fillet(2.5).faces(">X").edges().chamfer(1.0)
    l = l.intersect(env).union(board_posts())
    for y, z in (EAR_SCREWS if ears else []):
        l = l.union(pod_ear(y, POD_X1, POD_X1 + 1.8)).cut(cyl("x", (POD_X1 - 1, y, z), LID_CLR, 4))
    return l

RING_OD = LENS_POCKET_D + 0.4      # split ring, oversize so it springs against the pocket (0.1 was loose in PLA)
RING_TEST_T = (2.0, 2.2, 2.4)     # maker picks: the thickest that drops in fully

def lens_ring(t=2.2):
    x1 = X_LENS + LENS_POCKET_T / 2          # back wall of the lens pocket
    r = cyl("x", (x1 - t, YA, ZA), RING_OD, t).cut(cyl("x", (x1 - t - 1, YA, ZA), 21.5, t + 2))
    return r.cut(box(x1 - t - 1, x1 + 1, YA, YA + 20, ZA - 2.5, ZA + 2.5))

def lens_ring_set():
    """All test thicknesses in one plate, front faces level, thinnest first."""
    front = X_LENS + LENS_POCKET_T / 2 - RING_TEST_T[0]
    out = None
    for i, t in enumerate(RING_TEST_T):
        r = lens_ring(t).translate((front - (X_LENS + LENS_POCKET_T / 2 - t), 0, -29.0 * i))
        out = r if out is None else out.add(r.solids().vals())
    return out

def build():
    return {
        "KD02-A_optics_body": body(),
        "KD02-B_optics_lid": body_lid(),
        "KD02-C_oled_plate": oled_plate(),
        "KD02-C2_oled_plate_screen34mm": oled_plate(STANDOFF + 1.0),
        "KD02-C3_oled_plate_screen36mm": oled_plate(STANDOFF - 1.0),
        "KD02-D_board_pod": pod(),
        "KD02-E_pod_lid": pod_lid(),
        "KD02-F_lens_rings": lens_ring_set(),
    }

ORIENT = {   # rotation putting the flat face on the bed
    "KD02-A": ((1, 0, 0), 90), "KD02-B": ((1, 0, 0), -90), "KD02-C": ((0, 1, 0), 90),
    "KD02-D": ((0, 1, 0), -90), "KD02-E": ((0, 1, 0), 90), "KD02-F": ((0, 1, 0), -90),
}

def pod_fins():
    """Break-off print supports under the flange and neck (the pod prints groove side down)."""
    fins, z = None, ZA - 1.8
    while z < RAIL_Z0 - 1.0:
        under = 71.0 if z + 0.8 <= 1.5 else POD_FLOOR - 0.1     # flange / neck underside
        f = box(POD_X0, under - 0.2, FL_Y0 + 0.4, NK_Y1 - 0.4, z, z + 0.8)
        fins = f if fins is None else fins.union(f)
        z += 4.2
    return fins

def print_pose(name, p):
    if name.startswith("KD02-D"):
        p = p.add(pod_fins().solids().vals())
    ax, deg = ORIENT[name[:6]]
    s = p.rotate((0, 0, 0), ax, deg)
    bb = cq.Compound.makeCompound(s.solids().vals()).BoundingBox()
    return s.translate((-bb.center.x, -bb.center.y, -bb.zmin))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    os.makedirs(out, exist_ok=True)
    for n, p in build().items():
        cq.exporters.export(print_pose(n, p), os.path.join(out, n + ".stl"), tolerance=0.02, angularTolerance=0.15)
    print("ok")
