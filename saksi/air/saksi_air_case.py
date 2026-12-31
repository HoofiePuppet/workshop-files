#!/usr/bin/env python3
"""Saksi Air - draft 1 case (fit mock-up). (c) 2026 Hoofie Puppet, CC BY-NC-SA 4.0. All sizes in mm: edit, then run.
pip install manifold3d trimesh numpy matplotlib"""
import numpy as np, trimesh, manifold3d as m
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

# ---- SETTINGS (only SENSOR_W/L come from a listing; the rest are placeholders) ----
SENSOR_W, SENSOR_L, SENSOR_T = 27.0, 37.0, 1.6
PROBE_H, BACK_H = 7.0, 4.0          # sensor head above its board, parts below it
PLUG     = 6.0                      # room for the sensor plug beside the board
SHT_W, SHT_L = 13.0, 11.0
XIAO_L, XIAO_W = 21.0, 17.8
RTC_W, RTC_L = 16.0, 16.0
CLR, WALL, FLOOR, LID, END, DIV = 0.3, 1.6, 1.6, 1.8, 4.4, 1.2
USB_Z    = 3.9                      # centre of USB-C above inside floor
XIAO_Y   = 3.0                      # XIAO offset sideways, clear of the clock
LED_IN, LED_Y = 7.0, XIAO_Y + 4.0            # XIAO light: distance in from USB wall, and sideways

SW = SENSOR_W + 2*CLR
IW = END + SW + PLUG + DIV + 28.0
IL = SENSOR_L + 2*CLR + 14.0
IH = BACK_H + SENSOR_T + PROBE_H + 3.4
OW, OL = IW + 2*WALL, IL + 2*WALL
X0 = -IW/2
SX0, SX1 = X0+END, X0+END+SW                    # sensor board
SY1 = IL/2; SY0 = SY1 - SENSOR_L - 2*CLR
DX0 = SX1 + PLUG; DX1 = DX0 + DIV               # divider
RTC_C = (DX1+1+RTC_W/2, -IL/2+1.5+RTC_L/2)
BTN_XY = (19.0, -13.0)
CHIP_W, CHIP_L, CHIP_T, CHIP_RAISE, CHIP_GAP = 22.0, 26.0, 1.0, 0.5, 0.15
CHIP_C = (12.0, 7.0)
LED_XY = (IW/2-LED_IN, LED_Y)

def box(x0,x1,y0,y1,z0,z1):
    return m.Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cyl(x,y,z0,z1,d,n=64):
    return m.Manifold.cylinder(z1-z0, d/2, d/2, n).translate([x,y,z0])
def rbox(w,l,z0,z1,r):
    return m.Manifold.batch_hull([cyl(sx*(w/2-r),sy*(l/2-r),z0,z1,2*r) for sx in (-1,1) for sy in (-1,1)])
def fence(cx,cy,w,l,z0,z1,t=1.0):   # four corner brackets round a small board
    f = box(cx-w/2-CLR-t,cx+w/2+CLR+t,cy-l/2-CLR-t,cy+l/2+CLR+t,z0,z1)
    f -= box(cx-w/2-CLR,cx+w/2+CLR,cy-l/2-CLR,cy+l/2+CLR,z0-1,z1+1)
    f -= box(cx-w/2+3,cx+w/2-3,cy-l,cy+l,z0-1,z1+1)
    f -= box(cx-w,cx+w,cy-l/2+3,cy+l/2-3,z0-1,z1+1)
    return f
bosses = [(sx*(IW/2-2.2), sy*(IL/2-2.2)) for sx in (-1,1) for sy in (-1,1)]

def base():
    b = rbox(OW,OL,-FLOOR,IH,3.5) - box(X0,IW/2,-IL/2,IL/2,0,IH+1)
    for x in (SX0, SX1-2.0):                        # ledges under the sensor board
        for y in (SY0+1, SY1-7):
            b += box(x,x+2.0,y,y+6,-0.1,BACK_H)
    for y in (SY0+8, SY1-10):                       # board side stops
        b += box(SX0-1.2,SX0,y,y+4,-0.1,BACK_H+SENSOR_T)
        b += box(SX1,SX1+1.2,y,y+4,-0.1,BACK_H+SENSOR_T)
    b += box(SX0+8,SX1-8,SY0-1.2,SY0,-0.1,BACK_H+SENSOR_T)
    b += box(DX0,DX1,-IL/2-0.1,IL/2+0.1,-0.1,IH-4) - box(DX0-1,DX1+1,-6,6,5,IH)   # divider, open wire notch
    b += fence(SX0+SW/2, -IL/2+SHT_L/2+1.3, SHT_W, SHT_L, -0.1, 2.5)
    b += fence(*RTC_C, RTC_W, RTC_L, -0.1, 3.0)
    for y in (XIAO_Y-XIAO_W/2-CLR-1.2, XIAO_Y+XIAO_W/2+CLR):     # XIAO side rails
        b += box(IW/2-XIAO_L, IW/2-XIAO_L+8, y, y+1.2, -0.1, 3.0)
    b += box(IW/2-XIAO_L-1.5, IW/2-XIAO_L-CLR, XIAO_Y-5, XIAO_Y+5, -0.1, 3.0)                   # XIAO end stop
    for x,y in bosses:
        b += cyl(x,y,-0.1,IH,4.5); b -= cyl(x,y,IH-8,IH+1,1.7)                     # M2 self-tap pilot
    b -= box(IW/2-1, OW/2+1, XIAO_Y-4.9, XIAO_Y+4.9, USB_Z-2.0, USB_Z+2.0)                      # USB-C port
    b -= box(IW/2+0.8, OW/2+1, XIAO_Y-6.5, XIAO_Y+6.5, USB_Z-3.5, USB_Z+3.5)                    # cable collar recess
    for i in range(6):                              # side vents, sensor bay
        x = SX0 + 2 + i*5.0
        b -= box(x, x+2.0, -OL, OL, 3.0, IH-3)
    for i in range(-3,4):
        b -= box(-OW, X0+0.5, i*5.0-1, i*5.0+1, 3.0, IH-3)
    return b

def logo():   # eye + three vapor dots
    def circ(x,y,r): return m.CrossSection.circle(r,128).translate([x,y])
    def almond(a,h):
        R=(a*a+h*h)/(2*h); return circ(0,R-h,R) ^ circ(0,h-R,R)
    eye = (almond(12.0,6.0)-almond(9.4,4.4)).translate([0,-6]) + circ(0,-6,3.0)
    for x,y,d in ((0.2,9.0,3.6),(2.6,5.4,2.8),(1.0,2.2,2.0)):
        eye += circ(x,y,d/2)
    return eye

def plate(w,l,z0,z1,r):
    return rbox(w,l,z0,z1,r)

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
    eye = logo().translate([0,0.6]).scale([0.55,0.55]).translate([0,6.2])
    return eye + word("SAKSI",4.2).translate([0,-4.8]) + word("AIR",3.2).translate([0,-10.0])

def logo_chip():   # print flat; change filament at CHIP_T for the raised art
    c = plate(CHIP_W, CHIP_L, 0, CHIP_T, 3.0)
    return c + m.Manifold.extrude(chip_art(), CHIP_RAISE+0.1).translate([0,0,CHIP_T-0.1])

def lid():   # built as worn (z=0 is the underside of the lid)
    l = rbox(OW,OL,0,LID,3.5)
    for x,y in bosses:
        l -= cyl(x,y,-1,LID+1,2.3); l -= cyl(x,y,LID-1.0,LID+1,4.2)
    for i in range(7):                              # top vents over the sensor
        x = SX0 + 1 + i*4.0
        l -= box(x, x+2.0, SY0+3, SY1-6, -1, LID+1)
        l -= box(x, x+2.0, -IL/2+5, SY0-2, -1, LID+1)
    for y in (SY0+2, SY1-3):                        # pins that hold the sensor board down
        for x in (SX0+1.2, SX1-1.2):
            l += box(x-0.8,x+0.8,y-0.8,y+0.8,-(IH-BACK_H-SENSOR_T-0.2),0.1)
    bx,by = BTN_XY
    l += box(bx-4.2,bx+4.2,by-4.2,by+4.2,-5,0.1) - box(bx-3.15,bx+3.15,by-3.15,by+3.15,-6,0)
    l -= cyl(bx,by,-1,LID+1,4.2)
    lx,ly = LED_XY
    l += cyl(lx,ly,-(IH-6.5),0.1,5.2)               # light tube down to the XIAO light
    l -= cyl(lx,ly,-IH,LID+1,3.2)
    cx,cy = CHIP_C                                  # pocket for the logo chip
    l -= plate(CHIP_W+2*CHIP_GAP, CHIP_L+2*CHIP_GAP, LID-CHIP_T, LID+1, 3.0+CHIP_GAP).translate([cx,cy,0])
    return l

def button_cap(): return cyl(0,0,0,0.8,5.6) + cyl(0,0,0.7,0.8+LID+1.2,3.8)
def light_pipe(): return cyl(0,0,0,0.8,4.4) + cyl(0,0,0.7,IH-6.5+LID,3.0)

def export(name, p, outdir="."):
    mesh = p.to_mesh()
    tm = trimesh.Trimesh(np.array(mesh.vert_properties)[:,:3], np.array(mesh.tri_verts))
    if name == "lid":   # print outside face down
        tm.apply_transform(trimesh.transformations.rotation_matrix(np.pi,[1,0,0]))
    tm.apply_translation([0,0,-tm.bounds[0][2]])
    tm.export(f"{outdir}/SaksiAir_{name}.stl")
    print(name, "watertight", tm.is_watertight, "bodies", len(p.decompose()), "size", tm.extents.round(1))

if __name__ == "__main__":
    B, L = base(), lid()
    for n,p in dict(base=B, lid=L, button_cap=button_cap(), light_pipe=light_pipe(), logo_chip=logo_chip()).items():
        export(n,p)
    Lw = L.translate([0,0,IH])
    bx,by = BTN_XY
    dummies = dict(sensor=box(SX0+CLR,SX1-CLR,SY0+CLR,SY1-CLR,BACK_H,BACK_H+SENSOR_T),
        probe=cyl(SX0+SW/2,(SY0+SY1)/2,BACK_H+SENSOR_T,BACK_H+SENSOR_T+PROBE_H,20),
        xiao=box(IW/2-XIAO_L,IW/2,XIAO_Y-XIAO_W/2,XIAO_Y+XIAO_W/2,0,4.5),
        clock=box(RTC_C[0]-RTC_W/2,RTC_C[0]+RTC_W/2,RTC_C[1]-RTC_L/2,RTC_C[1]+RTC_L/2,0,8),
        sht=box(SX0+SW/2-SHT_W/2,SX0+SW/2+SHT_W/2,-IL/2+1.3,-IL/2+1.3+SHT_L,0,4),
        button=box(bx-3,bx+3,by-3,by+3,IH-5,IH))
    for n,d in dummies.items():
        print(n, "vs base", round((d^B).volume(),2), "vs lid", round((d^Lw).volume(),2))
    print("lid/base", round((Lw^B).volume(),2), "outer", OW, OL, IH+FLOOR+LID)
