#!/usr/bin/env python3
"""Saksi - draft 1 case (fit mock-up). (c) 2026 Hoofie Puppet, CC BY-NC-SA 4.0. All sizes in mm: edit, then run.
pip install manifold3d trimesh numpy matplotlib"""
import numpy as np, trimesh, manifold3d as m
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

# ---- SETTINGS (only SENSOR_W/L come from a listing; the rest are placeholders) ----
SENSOR_W, SENSOR_L, SENSOR_T = 27.0, 37.0, 1.6
PROBE_H  = 7.0    # sensor head below its board (skin side)
BACK_H   = 4.0    # parts on the other side of the sensor board
BATT_W, BATT_L, BATT_H = 25.0, 35.0, 5.0
PARTS_H  = 6.5    # XIAO, clock, load switch layer
CLR, WALL, FLOOR, LID, TRAY = 0.3, 1.6, 1.6, 1.8, 1.2
SIDE     = 4.4    # side strips for screw bosses and wires
STRAP_W  = 22.0
USB_W, USB_H = 9.8, 4.0
BTN_XY   = (-9.0, 8.0)
LED_XY   = (9.0, 6.0)
CHIP_W, CHIP_L, CHIP_T, CHIP_RAISE, CHIP_GAP = 24.0, 20.0, 1.0, 0.5, 0.15
CHIP_Y   = -7.0    # chip centre, below the button and light
LUG_H    = 12.0    # how high the lug curve starts on the case wall

IW = SENSOR_W + 2*CLR + 2*SIDE
IL = SENSOR_L + 2*CLR
TRAY_Z = PROBE_H + SENSOR_T + BACK_H            # above inside floor
IH = TRAY_Z + TRAY + BATT_H + PARTS_H
OW, OL = IW + 2*WALL, IL + 2*WALL

def box(x0,x1,y0,y1,z0,z1):
    return m.Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cyl(x,y,z0,z1,d,n=64):
    return m.Manifold.cylinder(z1-z0, d/2, d/2, n).translate([x,y,z0])
def rbox(w,l,z0,z1,r):
    pts=[(sx*(w/2-r),sy*(l/2-r)) for sx in (-1,1) for sy in (-1,1)]
    return m.Manifold.batch_hull([cyl(x,y,z0,z1,2*r) for x,y in pts])
bosses=[(sx*(IW/2-2.2), sy*(IL/2-2.2)) for sx in (-1,1) for sy in (-1,1)]

def lug(xa,xb,sy):   # strap ear that sweeps down from the case in one curve
    r = 0.7
    y0, yc, z0, zc = OL/2-1.5, OL/2+2.4, -FLOOR, -FLOOR+2.0
    top = zc+2.0
    side = [(y0, z0-1.5), (yc+0.5, z0-1.5), (yc+0.5, z0)]                 # flat bottom (trimmed below)
    phi = np.radians(75)                                                   # where the nose meets the sweep
    side += [(yc+2.0*np.cos(t), zc+2.0*np.sin(t)) for t in np.linspace(-np.pi/4, phi, 16)]   # nose
    p0 = np.array([yc+2.0*np.cos(phi), zc+2.0*np.sin(phi)])
    p1 = np.array([OL/2, p0[1] + (p0[0]-OL/2)/np.tan(phi)])               # keeps both ends smooth
    p2 = np.array([OL/2, LUG_H])
    side += [tuple((1-t)**2*p0 + 2*(1-t)*t*p1 + t**2*p2) for t in np.linspace(0,1,40)[1:]]
    side += [(y0, LUG_H)]
    core = m.CrossSection([[(float(y),float(z)) for y,z in side]]).offset(-r, m.JoinType.Round, 2.0, 48)
    e = m.Manifold.extrude(core, (xb-xa)-2*r).translate([0,0,xa+r])
    e = e.warp(lambda p: (p[2], p[0], p[1]))                              # profile into the Y-Z plane
    e = e.minkowski_sum(m.Manifold.sphere(r,32))
    e = e ^ box(xa-1, xb+1, y0, yc+4, z0, LUG_H+2)
    e -= m.Manifold.cylinder(8,0.6,0.6,32).rotate([0,90,0]).translate([xa-2.5,yc,zc])
    return e if sy>0 else e.mirror([0,1,0])

def base():
    b = rbox(OW,OL,-FLOOR,IH,3.5) - box(-IW/2,IW/2,-IL/2,IL/2,0,IH+1)
    for i in range(-4,5):                                   # skin-side vent slots
        b -= box(i*2.4-0.7, i*2.4+0.7, -10, 10, -FLOOR-1, 1)
    for sx in (-1,1):                                       # ledges and tray posts
        for y in (-9,9):
            xa,xb = sorted([sx*(SENSOR_W/2-1.5), sx*(IW/2+0.1)])
            b += box(xa,xb,y-2,y+2,0,PROBE_H)
            xa,xb = sorted([sx*(SENSOR_W/2+CLR), sx*(IW/2+0.1)])
            b += box(xa,xb,y-2,y+2,0,TRAY_Z)
    for x,y in bosses:
        b += cyl(x,y,0,IH,4.5)
        b -= cyl(x,y,IH-7,IH+1,1.7)                         # M2 self-tap pilot
    uz = TRAY_Z + TRAY + BATT_H + 0.5                       # USB-C opening, +X wall
    b -= box(IW/2-1, OW/2+1, -USB_W/2, USB_W/2, uz, uz+USB_H)
    for sy in (-1,1):                                       # strap lugs
        for sx in (-1,1):
            xa,xb = sorted([sx*(STRAP_W/2+0.2), sx*(STRAP_W/2+3.2)])
            b += lug(xa,xb,sy)
    return b

def tray():
    t = box(-IW/2+0.2, IW/2-0.2, -IL/2+0.2, IL/2-0.2, 0, TRAY)
    for x,y in bosses:                                      # square corner notches
        sx,sy = np.sign(x), np.sign(y)
        xa,xb = sorted([float(x-sx*2.5), float(sx*IW)]); ya,yb = sorted([float(y-sy*2.5), float(sy*IL)])
        t -= box(xa,xb,ya,yb,-1,TRAY+1)
    t -= box(-IW/2-1, -IW/2+5.6, -6, 6, -1, TRAY+1)         # open notch for sensor plug/wires
    for sy in (-1,1):                                       # battery end stops
        y0 = sy*(BATT_L/2+0.2); ya,yb = sorted([y0, y0+sy*0.6])
        t += box(-6,6,ya,yb,TRAY-0.1,TRAY+2)
    return t

def logo():   # eye + three vapor dots, drawn as seen on the worn watch
    def circ(x,y,r): return m.CrossSection.circle(r,128).translate([x,y])
    def almond(a,h):
        R=(a*a+h*h)/(2*h); return circ(0,R-h,R) ^ circ(0,h-R,R)
    cy = -6.0
    eye = (almond(12.0,6.0) - almond(9.4,4.4)).translate([0,cy]) + circ(0,cy,3.0)
    for x,y,d in ((0.2,9.0,3.6),(2.6,5.4,2.8),(1.0,2.2,2.0)):
        eye += circ(x,y,d/2)
    return eye.mirror([1,0])            # the lid is modelled face down

def word(text, cap):   # bold lettering as a flat shape, centred, cap = letter height in mm
    tp = TextPath((0,0), text, size=cap/0.729, prop=FontProperties(family="DejaVu Sans", weight="bold"))
    cs = m.CrossSection()
    for p in tp.to_polygons():
        q = p[:-1]
        if np.sum(q[:,0]*np.roll(q[:,1],-1) - np.roll(q[:,0],-1)*q[:,1]) < 0: q = q[::-1]
        c = m.CrossSection([q.tolist()]); cs = (cs - c) + (c - cs)      # even-odd fill keeps letter holes
    x0,y0,x1,y1 = cs.bounds()
    return cs.translate([-(x0+x1)/2, -(y0+y1)/2])

def chip_art():
    eye = logo().mirror([1,0]).translate([0,0.6]).scale([0.45,0.45]).translate([0,4.31])
    return eye + word("SAKSI",3.8).translate([0,-3.55]) + word("PULSO",3.2).translate([0,-7.85])

def logo_chip():   # print flat; change filament at CHIP_T for the raised art
    c = rbox(CHIP_W, CHIP_L, 0, CHIP_T, 3.0)
    return c + m.Manifold.extrude(chip_art(), CHIP_RAISE+0.1).translate([0,0,CHIP_T-0.1])

def lid():   # modelled print-side down: z=0 is the outside face
    l = rbox(OW,OL,0,LID,3.5)
    mir = lambda p: (-p[0], p[1])                           # flips over onto the base
    for x,y in bosses:
        l -= cyl(x,y,-1,LID+1,2.3); l -= cyl(x,y,-1,1.0,4.2)
    bx,by = mir(BTN_XY)
    l += box(bx-4.2,bx+4.2,by-4.2,by+4.2,LID-0.1,LID+5) - box(bx-3.15,bx+3.15,by-3.15,by+3.15,LID,LID+6)
    l -= cyl(bx,by,-1,LID+1,4.2)
    lx,ly = mir(LED_XY)
    l -= cyl(lx,ly,-1,LID+1,3.2)
    l -= rbox(CHIP_W+2*CHIP_GAP, CHIP_L+2*CHIP_GAP, -1, CHIP_T, 3.0+CHIP_GAP).translate([0,CHIP_Y,0])   # logo chip pocket
    return l

def button_cap(): return cyl(0,0,0,0.8,5.6) + cyl(0,0,0.7,0.8+LID+1.2,3.8)
def light_pipe(): return cyl(0,0,0,0.8,4.4) + cyl(0,0,0.7,0.8+LID+2.0,3.0)

parts = dict(base=base(), tray=tray(), lid=lid(), button_cap=button_cap(), light_pipe=light_pipe(), logo_chip=logo_chip())
if __name__ == "__main__":
    for name,p in parts.items():
        mesh = p.to_mesh()
        tm = trimesh.Trimesh(np.array(mesh.vert_properties)[:,:3], np.array(mesh.tri_verts))
        tm.apply_translation([0,0,-tm.bounds[0][2]])
        tm.export(f"Saksi_{name}.stl")
        print(name, "watertight", tm.is_watertight, "bodies", len(p.decompose()), "size", tm.extents.round(1))
    # fit check: board, battery and tray must not collide with the base
    sb = box(-SENSOR_W/2,SENSOR_W/2,-SENSOR_L/2,SENSOR_L/2,PROBE_H,PROBE_H+SENSOR_T)
    tr = parts["tray"].translate([0,0,TRAY_Z])
    print("board/base", round((sb ^ parts["base"]).volume(),3), "tray/base", round((tr ^ parts["base"]).volume(),3))
    print("outer", OW, OL, round(IH+FLOOR+LID,1))
