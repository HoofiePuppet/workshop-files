"""
Acrylic scoring jig (parametric CadQuery). Designer: Hoofie Puppet. License CC BY-NC-SA 4.0.

Holds a steel ruler at exactly 25 mm or 35 mm from the sheet's edge so you can score
acrylic with a scoring blade / utility knife and snap it. Made for Kodigo splitter pieces
(25 x 35 mm) cut from a 4" x 4" (101.6 mm) sheet, 1.5 mm thick.

Coordinates (mm): X = across (fence at X = 0), Y = along the ruler, Z = up.
Sheet drops in from above (pocket X 0..102, Y 0..102), pushed against the fence at X = 0.
The ruler lies ON the sheet along Y; its back edge butts the two stop posts.
  35 mm cut: ruler back edge touches the posts directly.
  25 mm cut: drop a 10 mm spacer (part C) between each post and the ruler.
Two hold-down bars (part B) press the ruler onto the raised plateaus at both ends.

Hardware: 2 x M3 x 16 bolts + 2 x M3 hex nuts (5.5 mm AF; nut sits in the open pocket under the
          base, fit it with the base upside down; loosen, don't remove, the bolts or the nuts drop out),
          optional 2 x M3 washers, optional 4 x (4 x 20 mm) countersunk wood screws for the 4.2 mm
          bench holes (or double-sided tape / two clamps).
          Bolt stack: bar 6 + pad 2.5 + base 8; M3 x 16 tip ends ~0.5 mm above the base underside.
Print: PETG or PLA, 0.2 mm layers, 5 walls, 30% gyroid, no supports (base prints flat).
Parts: A base x1, B clamp bar x2, C spacer x2.
"""
import os, sys
import cadquery as cq

# ---- measured / chosen ----
RULER_W = 32.0          # steel ruler width (measured)
RULER_T = 1.0           # steel ruler thickness (measured)
SHEET_T = 1.5           # acrylic thickness (raise to 2.0 if your sheet is 2 mm)
SHEET_L = 101.6         # 4 inch
CUT_A, CUT_B = 25.0, 35.0
SPACER_W = CUT_B - CUT_A            # 10

# ---- base ----
T = 8.0                              # base plate thickness
X0, X1 = -16.0, 122.0               # base extents in X
YF, YB = -24.0, 126.0               # base extents in Y (plateaus at both ends)
Y_S0, Y_S1 = 0.0, 102.0             # sheet zone
PLAT = SHEET_T                      # plateaus sit sheet thickness above the base so the ruler lies flat
FENCE_T, FENCE_H = 4.0, 5.0
X_FAR = 102.0                        # far fence face (sheet 101.6 + 0.4 clearance)
TAB_W, TAB_D, TAB_H = 22.0, 4.0, 2.5   # front stop tab for strips
POST_X = CUT_B + RULER_W            # stop face for the ruler back edge (67)
POST_W, POST_D, POST_H = 4.0, 8.0, 5.0
BOSS_X0, BOSS_X1 = POST_X + 1.0, 90.0
BOLT_X = 79.0
CLAMP_Y = 12.0                      # clamp zone depth (Y)
BOLT_D, NUT_AF, NUT_H = 3.4, 6.2, 3.2
SCREW_D, SCREW_HEAD = 4.2, 8.5
MARK = "HP-SCORE-26"
# spacer storage pockets (back left corner of the plateau, clear of the sheet zone and the ruler)
SP_XC = (7.0, 17.5)                 # pocket centres in X
SP_YC = 113.2                       # pocket centre in Y
SP_W, SP_L, SP_DEPTH = 8.6, 10.4, 3.5   # pocket: 8.6 across (spacer 8), 10.4 long (spacer 10), spacer stands 1.5 proud
SP_RIB, SP_RIB_L = 0.4, 4.0         # friction ribs on the long walls: raise to grip tighter, lower if too tight

BOSS_TOP = T + PLAT + RULER_T       # clamp bar bottom plane


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def end_features(front=True):
    """plateau + post + boss + bolt hole + nut pocket for one end; built for the front, mirrored for the back."""
    # front end occupies Y -24..0
    plat = box(0, BOSS_X1, YF, 0, T, T + PLAT)
    post = box(POST_X, POST_X + POST_W, YF, YF + POST_D, T + PLAT, T + PLAT + POST_H)
    boss = box(BOSS_X0, BOSS_X1, -CLAMP_Y - 1, -1, T + PLAT, BOSS_TOP)
    return plat.union(post).union(boss)


def base():
    b = box(X0, X1, YF, YB, 0, T)
    f = end_features()
    b = b.union(f)
    back = end_features().mirror("XZ", (0, (Y_S0 + Y_S1) / 2, 0))
    b = b.union(back)
    # fence along X = 0 (sheet zone only)
    b = b.union(box(-FENCE_T, 0, Y_S0, Y_S1, T, T + FENCE_H))
    # far fence (sheet drops in from above between the two fences)
    b = b.union(box(X_FAR, X_FAR + FENCE_T, Y_S0, Y_S1, T, T + FENCE_H))
    # stop tabs front (Y<0) and back (Y>102): near the fence (X 0..22) and at the far end (X 92..102);
    # they stay clear of the ruler (X 25..67) and of the clamp bars (X up to 90)
    for (x0, x1) in ((0, TAB_W), (92.0, X_FAR)):
        b = b.union(box(x0, x1, -TAB_D, 0, T, T + PLAT + TAB_H))
        b = b.union(box(x0, x1, Y_S1, Y_S1 + TAB_D, T, T + PLAT + TAB_H))
    # bolt holes + nut pockets (both ends)
    for yc in (-CLAMP_Y / 2 - 1, Y_S1 + CLAMP_Y / 2 + 1):
        b = b.cut(cq.Workplane("XY").circle(BOLT_D / 2).extrude(T + 4).translate((BOLT_X, yc, -1)))
        b = b.cut(cq.Workplane("XY").polygon(6, NUT_AF / 0.8660254).extrude(NUT_H + 1)
                  .translate((BOLT_X, yc, -1)))
    # bench screw holes, countersunk from the top (flange areas, clear of the sheet)
    for (x, y) in ((-10, 20), (-10, 82), (113, 20), (113, 82)):
        h = cq.Workplane("XY").circle(SCREW_D / 2).extrude(T + 2).translate((x, y, -1))
        cs = (cq.Workplane("XY").circle(SCREW_D / 2).workplane(offset=T - 2.2).circle(SCREW_HEAD / 2)
              .loft().translate((x, y, 0)))
        cs = cq.Workplane("XY").add(cq.Solid.makeCone(SCREW_D / 2, SCREW_HEAD / 2 + 0.3, 2.5,
                                    pnt=cq.Vector(x, y, T - 2.5), dir=cq.Vector(0, 0, 1)))
        b = b.cut(h).cut(cs)
    # setup labels engraved 0.8 mm on the right flange (X 106..122), reading along Y, clear of the bench holes
    for (lines, yc) in ((("35 mm CUT", "NO SPACER"), 51.0), (("25 mm CUT", "SPACER IN"), -5.0)):
        for ln, xc in zip(lines, (109.5, 117.0)):
            t = (cq.Workplane("XY").workplane(offset=T).transformed(rotate=(0, 0, 90))
                 .text(ln, 6, -0.8, kind="bold", halign="center", valign="center"))
            b = b.cut(t.translate((xc, yc, 0)))
    # spacer storage: friction-held pockets (two ribs squeeze the 8 mm width) + a finger notch at one end
    top = T + PLAT
    for xc in SP_XC:
        pk = box(xc - SP_W / 2, xc + SP_W / 2, SP_YC - SP_L / 2, SP_YC + SP_L / 2, top - SP_DEPTH, top + 1)
        for sx in (xc - SP_W / 2, xc + SP_W / 2 - SP_RIB):
            pk = pk.cut(box(sx, sx + SP_RIB, SP_YC - SP_RIB_L / 2, SP_YC + SP_RIB_L / 2, top - SP_DEPTH - 1, top + 2))
        notch = (cq.Workplane("XY").circle(3.0).extrude(SP_DEPTH + 1)
                 .translate((xc, SP_YC + SP_L / 2, top - SP_DEPTH)))
        b = b.cut(pk).cut(notch)
    # hidden mark on the underside (0.4 mm deboss, reads correctly from below)
    txt = (cq.Workplane("XY").workplane(offset=0).transformed(rotate=(180, 0, 0))
           .center(0, 0).text(MARK, 6, -0.4, kind="bold", halign="center", valign="center"))
    txt = txt.translate((50, 62, 0)).mirror("YZ", (50, 0, 0)) if False else txt.translate((50, 62, 0))
    b = b.cut(txt)
    return b


def clamp_bar():
    """Lever clamp: the bar pivots on a small foot at the far (boss) end; a 0.4 mm pad under the
    ruler zone presses the ruler down when the bolt (between foot and pad) is tightened.
    Local Z = 0 is the boss top plane (= nominal ruler top). Bar top stays at Z = 6."""
    L0, L1 = 32.0, 90.0
    body = box(L0, L1, 0, CLAMP_Y, 0.5, 6.0).edges("|Z").fillet(2.0)
    pad = box(L0, 66.0, 1.0, CLAMP_Y - 1.0, -0.4, 0.5)      # presses the ruler
    foot = box(85.0, L1, 1.0, CLAMP_Y - 1.0, 0.0, 0.5)      # rests on the boss (pivot)
    bar = body.union(pad).union(foot)
    bar = bar.cut(cq.Workplane("XY").circle(BOLT_D / 2).extrude(9).translate((BOLT_X, CLAMP_Y / 2, -1)))
    return bar


def spacer():
    return box(0, SPACER_W, 0, POST_D, 0, POST_H)


def build(outdir):
    os.makedirs(outdir, exist_ok=True)
    parts = {"JIG-A_base": base(), "JIG-B_clamp_bar_x2": clamp_bar(), "JIG-C_spacer_x2": spacer()}
    for name, p in parts.items():
        cq.exporters.export(p, os.path.join(outdir, name + ".stl"), tolerance=0.01, angularTolerance=0.1)
    return parts


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    ps = build(out)
    for n, p in ps.items():
        bb = p.val().BoundingBox()
        print(n, round(bb.xlen, 1), round(bb.ylen, 1), round(bb.zlen, 1), "vol", round(p.val().Volume()))
