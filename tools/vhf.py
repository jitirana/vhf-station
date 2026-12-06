#!/usr/bin/env python3
# Two drawings: 2 m ground-plane antenna, and the VHF station wiring.
import math
import sys


def svg(W, H, title):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         'font-family="Arial, Helvetica, sans-serif" font-size="14">',
         f'<title>{title}</title>', f'<rect width="{W}" height="{H}" fill="#ffffff"/>']
    return o


def notes(o, x, y, w, h, items, lh=24):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fafbfc" stroke="#c9ced6" stroke-width="1.5"/>')
    yy = y + 28
    for k, t in items:
        fw = ' font-weight="bold"' if k == "b" else ''
        o.append(f'<text x="{x+20}" y="{yy}" font-size="13"{fw}>{t}</text>')
        yy += lh


# ===================== antenna =====================
W, H = 1400, 1150
o = svg(W, H, "2 m ground-plane antenna")
A = o.append
A(f'<text x="{W/2}" y="40" text-anchor="middle" font-size="21" font-weight="bold">2 m quarter-wave ground-plane antenna (145 MHz) - side view</text>')
A(f'<text x="{W/2}" y="64" text-anchor="middle" font-size="13" fill="#55606e">Vertical radiator on the SO-239 centre pin, 4 radials on the flange screws bent 45 degrees down: about 50 ohm, SWR under 1.5 after trimming.</text>')

# scale: 1 cm = 8 px
S = 8
fx, fy = 470, 560            # SO-239 flange centre
rad_len, radi_len = 49 * S, 52 * S
# mast
A(f'<rect x="{fx-14}" y="{fy+60}" width="28" height="300" fill="#c4c9cf" stroke="#8a8f96"/>')
A(f'<text x="{fx-20}" y="{fy+300}" text-anchor="end" font-size="13" fill="#55606e" stroke="#ffffff" stroke-width="4" paint-order="stroke">mast (metal or PVC)</text>')
# bracket
A(f'<path d="M{fx-60} {fy+12} H{fx+60} V{fy+24} H{fx+20} V{fy+110} H{fx-20} V{fy+24} H{fx-60} Z" fill="#9aa3ab" stroke="#55606e" stroke-width="1.5"/>')
for yy in (fy + 70, fy + 100):
    A(f'<path d="M{fx-26} {yy} H{fx+26}" stroke="#55606e" stroke-width="5" stroke-linecap="round"/>')
A(f'<text x="{fx-105}" y="{fy+70}" text-anchor="end" font-size="12">aluminium L-bracket,</text>')
A(f'<text x="{fx-105}" y="{fy+86}" text-anchor="end" font-size="12">2 U-bolts to the mast</text>')
# flange
A(f'<rect x="{fx-26}" y="{fy-6}" width="52" height="12" fill="#d0d4d8" stroke="#55606e" stroke-width="1.5"/>')
A(f'<rect x="{fx-11}" y="{fy+6}" width="22" height="26" fill="#b8bcc2" stroke="#55606e"/>')
# radiator
A(f'<path d="M{fx} {fy-6} V{fy-6-rad_len}" stroke="#b08d2a" stroke-width="6" stroke-linecap="round"/>')
A(f'<path d="M{fx+60} {fy-6} V{fy-6-rad_len}" stroke="#1f5fa8" stroke-width="1.5"/>')
A(f'<path d="M{fx+52} {fy-6} H{fx+68} M{fx+52} {fy-6-rad_len} H{fx+68}" stroke="#1f5fa8" stroke-width="1.5"/>')
A(f'<text x="{fx+75}" y="{fy-6-rad_len/2}" font-size="16" font-weight="bold" fill="#1f5fa8">49 cm</text>')
A(f'<text x="{fx+75}" y="{fy-6-rad_len/2+20}" font-size="12" fill="#1f5fa8">radiator (cut at 51 cm,</text>')
A(f'<text x="{fx+75}" y="{fy-6-rad_len/2+36}" font-size="12" fill="#1f5fa8">trim down to SWR minimum)</text>')
A(f'<text x="{fx-14}" y="{fy-6-rad_len-14}" text-anchor="middle" font-size="12">tip: rounded or with a small cap (safety)</text>')
# radials at 45 degrees (two visible, two front/back foreshortened)
c = math.cos(math.radians(45))
for sgn in (-1, 1):
    x2, y2 = fx + sgn * radi_len * c, fy + radi_len * c
    A(f'<path d="M{fx+sgn*22} {fy} L{x2} {y2}" stroke="#7d868e" stroke-width="5" stroke-linecap="round"/>')
for sgn in (-1, 1):  # front/back radials, shorter in projection
    x2, y2 = fx + sgn * radi_len * c * 0.35, fy + radi_len * c
    A(f'<path d="M{fx} {fy+2} L{x2} {y2}" stroke="#a9b0b7" stroke-width="4" stroke-linecap="round" stroke-dasharray="10 5"/>')
x2, y2 = fx + radi_len * c, fy + radi_len * c
A(f'<text x="{(fx+x2)/2+30}" y="{(fy+y2)/2-6}" font-size="16" font-weight="bold" fill="#55606e">52 cm</text>')
A(f'<text x="{(fx+x2)/2+30}" y="{(fy+y2)/2+12}" font-size="12" fill="#55606e">4 radials, 45 degrees down</text>')
# 45 deg arc
A(f'<path d="M{fx+130} {fy} A130 130 0 0 1 {fx+130*c} {fy+130*c}" stroke="#d62728" stroke-width="1.5" fill="none"/>')
A(f'<path d="M{fx+26} {fy} H{fx+150}" stroke="#d62728" stroke-width="1" stroke-dasharray="4 3"/>')
A(f'<text x="{fx+140}" y="{fy+50}" font-size="13" font-weight="bold" fill="#d62728">45</text>')
# coax
A(f'<path d="M{fx} {fy+32} C{fx+40} {fy+60} {fx+30} {fy+150} {fx+20} {fy+200} V{fy+310}" stroke="#222" stroke-width="6" fill="none"/>')
A(f'<text x="{fx+36}" y="{fy+225}" font-size="12" stroke="#ffffff" stroke-width="4" paint-order="stroke">coax taped down the mast</text>')
A(f'<text x="{fx+36}" y="{fy+241}" font-size="12" stroke="#ffffff" stroke-width="4" paint-order="stroke">every 30-40 cm, to the station</text>')

# detail: SO-239 seen from above
dx, dy = 1050, 200
A(f'<rect x="{dx-210}" y="{dy-110}" width="420" height="360" rx="8" fill="#f4f7fa" stroke="#c9ced6" stroke-width="1.5"/>')
A(f'<text x="{dx}" y="{dy-82}" text-anchor="middle" font-size="15" font-weight="bold">Detail: SO-239 seen from above</text>')
A(f'<rect x="{dx-60}" y="{dy-20}" width="120" height="120" rx="6" fill="#d0d4d8" stroke="#55606e" stroke-width="2"/>')
A(f'<circle cx="{dx}" cy="{dy+40}" r="26" fill="#e3e6ea" stroke="#55606e" stroke-width="2"/>')
A(f'<circle cx="{dx}" cy="{dy+40}" r="7" fill="#b08d2a"/>')
for hx, hy, ex, ey in ((-44, -4, -150, -60), (44, -4, 150, -60), (-44, 84, -150, 140), (44, 84, 150, 140)):
    A(f'<path d="M{dx+hx} {dy+hy+20} L{dx+ex} {dy+ey+40}" stroke="#7d868e" stroke-width="6" stroke-linecap="round"/>')
    A(f'<circle cx="{dx+hx}" cy="{dy+hy+20}" r="7" fill="#ffffff" stroke="#55606e" stroke-width="2"/>')
A(f'<text x="{dx}" y="{dy+205}" text-anchor="middle" font-size="12">radials at 90 degrees to each other, one per flange hole:</text>')
A(f'<text x="{dx}" y="{dy+222}" text-anchor="middle" font-size="12">ring terminal or a loop in the rod + M3 screw, nut and washer</text>')
A(f'<text x="{dx}" y="{dy+239}" text-anchor="middle" font-size="12">radiator soldered into the centre pin cup (golden)</text>')

# detail: weather sealing
ex_, ey_ = 1050, 640
A(f'<rect x="{ex_-210}" y="{ey_-70}" width="420" height="170" rx="8" fill="#fbf7ef" stroke="#d8c7a3" stroke-width="1.5"/>')
A(f'<text x="{ex_}" y="{ey_-44}" text-anchor="middle" font-size="15" font-weight="bold">Weather sealing</text>')
for i, t in enumerate(["Silicone (neutral cure) over the centre-pin solder joint.",
                       "Self-amalgamating tape over the PL-259 / SO-239 joint,",
                       "then black electrical tape over it (UV).",
                       "Leave a drip loop in the coax below the antenna.",
                       "Radiator and radials: brass, copper or aluminium rod 2-4 mm."]):
    A(f'<text x="{ex_-190}" y="{ey_-16+i*20}" font-size="12.5">{t}</text>')

notes(o, 40, 880, W - 80, 250, [
    ("b", "Materials (about R$ 30-50)"),
    ("", "1 SO-239 panel jack with square 4-hole flange.  5 rods of brass, copper or aluminium, 2-4 mm, about 55 cm each (or 2.5 mm2 solid copper wire, stiff)."),
    ("", "4 x M3 screws, nuts, ring terminals.  Aluminium L-bracket + 2 U-bolts.  Silicone, self-amalgamating tape.  Coax with PL-259."),
    ("b", "Tuning (UV-5R on LOW, straight into the SWR meter - not the Mirage yet)"),
    ("", "1. Start with the radiator at 51 cm.  Measure SWR at 144.0, 145.5 and 147.5 MHz.  Antenna in its final place, at least 1-2 m from metal objects."),
    ("", "2. If SWR is lowest at 144.0 (or below the band), the radiator is long: cut 5 mm and measure again.  Repeat until the minimum is near 145.5 MHz."),
    ("", "3. Target: SWR under 1.5 over 144-148 MHz.  Bend the radials a little more down (raises impedance) or up (lowers it) to improve the minimum."),
    ("b", "Height matters more than power on VHF: put it as high and clear as possible.  Ground the mast and the coax shield at the surge protector (see the station drawing)."),
], lh=26)
A('</svg>')
open(sys.argv[1], "w").write("\n".join(o) + "\n")

# ===================== station =====================
W, H = 1400, 1080
o = svg(W, H, "VHF station wiring")
A = o.append
A(f'<text x="{W/2}" y="40" text-anchor="middle" font-size="21" font-weight="bold">2 m VHF station: UV-5R + Mirage B23A + S-360-12 + LPF + antenna</text>')
A(f'<text x="{W/2}" y="64" text-anchor="middle" font-size="13" fill="#55606e">Black = coax (RF).  Red/black pairs = 13.8 V DC.  Green = ground.  UV-5R always on LOW (1 W) when the Mirage is in line.</text>')


def box(x, y, w, h, t1, t2="", t3="", fill="#e6f0fb", st="#1f5fa8"):
    A(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{st}" stroke-width="2"/>')
    A(f'<text x="{x+w/2}" y="{y+28}" text-anchor="middle" font-weight="bold" font-size="15">{t1}</text>')
    if t2:
        A(f'<text x="{x+w/2}" y="{y+48}" text-anchor="middle" font-size="12">{t2}</text>')
    if t3:
        A(f'<text x="{x+w/2}" y="{y+65}" text-anchor="middle" font-size="12" fill="#55606e">{t3}</text>')


def coax(d, label=None, lx=0, ly=0, anchor="middle"):
    A(f'<path d="{d}" stroke="#222" stroke-width="6" fill="none" stroke-linejoin="round"/>')
    if label:
        A(f'<text x="{lx}" y="{ly}" text-anchor="{anchor}" font-size="12" fill="#333">{label}</text>')


def dc(d, color):
    A(f'<path d="{d}" stroke="{color}" stroke-width="4" fill="none" stroke-linejoin="round"/>')


# blocks (row at y=380)
by = 380
box(60, by, 180, 90, "Baofeng UV-5R", "power: LOW (1 W)", "SMA female on the radio")
box(340, by, 200, 90, "Mirage B23A", "switch: FM, POWER ON", "PREAMP optional", "#fff4e0", "#b46900")
box(640, by, 170, 90, "2 m LPF", "the filter you build", "docs: lpf-2m", "#eef7ee", "#2f7d4f")
box(890, by, 170, 90, "SWR / power", "meter (covers 144 MHz)", "", "#f1ecfa", "#6d3fc0")
box(1150, by + 260, 190, 80, "Surge protector", "coax lightning arrester", "", "#fdecec", "#c0392b")
# antenna on mast
mx = 1245
A(f'<rect x="{mx-8}" y="120" width="16" height="230" fill="#c4c9cf" stroke="#8a8f96"/>')
A(f'<path d="M{mx} 120 V40" stroke="#b08d2a" stroke-width="5"/>')
A(f'<path d="M{mx} 120 L{mx-55} 175 M{mx} 120 L{mx+55} 175 M{mx} 122 L{mx-20} 175 M{mx} 122 L{mx+20} 175" stroke="#7d868e" stroke-width="4"/>')
A(f'<text x="{mx+30}" y="80" font-weight="bold">Antenna</text>')
A(f'<text x="{mx+30}" y="98" font-size="12">ground plane, high</text>')
A(f'<text x="{mx+30}" y="114" font-size="12">and clear</text>')
A(f'<text x="{mx-14}" y="300" text-anchor="end" font-size="12" fill="#55606e">mast</text>')

# coax runs
coax(f"M240 {by+45} H340", "SMA male", 290, by + 30)
A(f'<text x="290" y="{by+68}" text-anchor="middle" font-size="12" fill="#333">to PL-259</text>')
A(f'<text x="348" y="{by+22}" font-size="11" font-weight="bold" fill="#b46900">IN</text>')
coax(f"M540 {by+45} H640", "PL-259 jumper", 590, by + 30)
A(f'<text x="536" y="{by+22}" text-anchor="end" font-size="11" font-weight="bold" fill="#b46900">OUT</text>')
coax(f"M810 {by+45} H890", "jumper", 850, by + 30)
coax(f"M1060 {by+45} H1110 V{by+300} H1150", "main coax", 1118, by + 180, "start")
A(f'<text x="1118" y="{by+196}" font-size="11" fill="#55606e">RG-8X up to 10 m,</text>')
A(f'<text x="1118" y="{by+211}" font-size="11" fill="#55606e">RG-213 / LMR-400 longer</text>')
coax(f"M1340 {by+300} H1370 V340 H{mx+30} V180 L{mx+5} 135")
A(f'<text x="1362" y="{by+120}" text-anchor="end" font-size="11" fill="#55606e">to the antenna</text>')
A(f'<text x="1362" y="{by+135}" text-anchor="end" font-size="11" fill="#55606e">(drip loop)</text>')

# power supply
py = 700
box(300, py, 260, 100, "PSU S-360-12", "set V.ADJ to 13.8 V (no load)", "mains earth wire on the earth terminal", "#eef2f7", "#55606e")
# fuse and wires to Mirage
dc(f"M400 {py} V{by+190} H430 V{by+90}", "#d62728")
dc(f"M460 {py} V{by+210} H470 V{by+90}", "#222")
A(f'<rect x="383" y="{by+228}" width="34" height="16" rx="6" fill="#ffffff" stroke="#222" stroke-width="2"/>')
A(f'<text x="376" y="{by+232}" text-anchor="end" font-size="12" font-weight="bold">fuse 10 A</text>')
A(f'<text x="376" y="{by+248}" text-anchor="end" font-size="11" fill="#55606e">2 x 2.5 mm2 wire</text>')
A(f'<text x="478" y="{by+150}" font-size="11">13.8 V</text>')
# optional UV-5R battery eliminator
dc(f"M330 {py} V{py-30} H150 V{by+90}", "#e07b00")
A(f'<text x="160" y="{py-48}" font-size="11" fill="#b06000">optional: UV-5R battery eliminator (12 V)</text>')
A(f'<text x="160" y="{py-14}" font-size="11" fill="#b06000">or simply use the radio battery</text>')
A(f'<rect x="138" y="{by+150}" width="24" height="12" rx="5" fill="#fff" stroke="#e07b00" stroke-width="2"/>')
A(f'<text x="172" y="{by+160}" font-size="11" fill="#b06000">fuse 2 A</text>')

# ground bus
gy = 900
A(f'<path d="M100 {gy} H1388" stroke="#2f7d4f" stroke-width="6"/>')
A(f'<text x="110" y="{gy-10}" font-size="13" font-weight="bold" fill="#2f7d4f">ground bus (copper bar or thick wire)</text>')
for x, top in ((430, py + 100), (532, by + 90), (725, by + 90), (1245, by + 340)):
    A(f'<path d="M{x} {top} V{gy}" stroke="#2f7d4f" stroke-width="3" stroke-dasharray="7 4"/>')
A(f'<path d="M{mx+8} 345 H1388 V{gy}" stroke="#2f7d4f" stroke-width="3" stroke-dasharray="7 4" fill="none"/>')
A(f'<text x="1382" y="{gy-20}" text-anchor="end" font-size="11" fill="#2f7d4f">mast ground</text>')
# ground rod
A(f'<path d="M1200 {gy} V{gy+50}" stroke="#2f7d4f" stroke-width="5"/>')
A(f'<path d="M1180 {gy+50} H1220 M1188 {gy+58} H1212 M1196 {gy+66} H1204" stroke="#2f7d4f" stroke-width="3"/>')
A(f'<text x="1170" y="{gy+60}" text-anchor="end" font-size="12" font-weight="bold" fill="#2f7d4f">ground rod (copper-clad, 1.5-2.4 m)</text>')

notes(o, 40, 990, W - 80, 75, [
    ("", "Order of tests: 1) UV-5R alone -> SWR meter -> antenna: tune to SWR under 1.5.  2) add the LPF: SWR still under 1.5.  3) add the Mirage: about 15-20 W on LOW."),
    ("", "Never key the Mirage without the antenna (or a 50 ohm dummy load).  Unplug the main coax from the station during thunderstorms."),
], lh=22)
A('</svg>')
open(sys.argv[2], "w").write("\n".join(o) + "\n")
