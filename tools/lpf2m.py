#!/usr/bin/env python3
# 2 m low-pass filter drawing: 7-pole Chebyshev 0.1 dB, fc ~160 MHz, 50 ohm.
import sys
W, H = 1400, 1100
o = []
A = o.append
A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
  'font-family="Arial, Helvetica, sans-serif" font-size="14">')
A('<title>2 m low-pass filter</title>')
A(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
A(f'<text x="{W/2}" y="40" text-anchor="middle" font-size="21" font-weight="bold">2 m low-pass filter (144-148 MHz) - 7-pole Chebyshev, 50 ohm, up to 50 W</text>')
A(f'<text x="{W/2}" y="64" text-anchor="middle" font-size="13" fill="#55606e">Goes between the Mirage B23A output and the antenna (or SWR meter). Cutoff about 160 MHz; 2nd harmonic (290 MHz) about -50 dB.</text>')

# ---------- schematic ----------
Y, G = 170, 300


def coil(x1, x2, y, name, val, turns=5):
    A(f'<path d="M{x1} {y} H{x1+15}" stroke="#222" stroke-width="2.5"/>')
    w = (x2 - x1 - 30) / turns
    d = f"M{x1+15} {y}" + "".join(f" a{w/2} {w/2} 0 0 1 {w} 0" for _ in range(turns))
    A(f'<path d="{d}" stroke="#b8730a" stroke-width="3" fill="none"/>')
    A(f'<path d="M{x2-15} {y} H{x2}" stroke="#222" stroke-width="2.5"/>')
    cx = (x1 + x2) / 2
    A(f'<text x="{cx}" y="{y-58}" text-anchor="middle" font-weight="bold">{name}</text>')
    A(f'<text x="{cx}" y="{y-42}" text-anchor="middle" font-size="12" fill="#55606e">{val}</text>')


def cap(x, name, val, sub):
    A(f'<path d="M{x} {Y} V{Y+52} M{x-22} {Y+52} H{x+22} M{x-22} {Y+64} H{x+22} M{x} {Y+64} V{G}" stroke="#222" stroke-width="2.5" fill="none"/>')
    A(f'<circle cx="{x}" cy="{Y}" r="4.5" fill="#222"/>')
    A(f'<text x="{x+28}" y="{Y+56}" font-weight="bold">{name}</text>')
    A(f'<text x="{x+28}" y="{Y+73}" font-size="12">{val}</text>')
    A(f'<text x="{x+28}" y="{Y+89}" font-size="11" fill="#55606e">{sub}</text>')


def so239(x, label, left):
    A(f'<circle cx="{x}" cy="{Y}" r="18" fill="#e3e6ea" stroke="#55606e" stroke-width="2"/>')
    A(f'<circle cx="{x}" cy="{Y}" r="5" fill="#b08d2a"/>')
    A(f'<path d="M{x} {Y+18} V{G}" stroke="#222" stroke-width="2.5" stroke-dasharray="6 4"/>')
    A(f'<text x="{x}" y="{Y-30}" text-anchor="middle" font-weight="bold">{label}</text>')
    A(f'<text x="{x}" y="{Y-48}" text-anchor="middle" font-size="12" fill="#55606e">SO-239</text>')


xs = dict(IN=90, C1=230, C3=530, C5=830, C7=1130, OUT=1300)
so239(xs["IN"], "IN (from Mirage)", True)
so239(xs["OUT"], "OUT (antenna)", False)
A(f'<path d="M{xs["IN"]+18} {Y} H{xs["C1"]} M{xs["C7"]} {Y} H{xs["OUT"]-18}" stroke="#222" stroke-width="2.5"/>')
coil(xs["C1"], xs["C3"], Y, "L2", "70 nH - 4 turns")
coil(xs["C3"], xs["C5"], Y, "L4", "78 nH - 4 turns (tighter)")
coil(xs["C5"], xs["C7"], Y, "L6", "70 nH - 4 turns")
cap(xs["C1"], "C1", "22 pF", "NP0, 1 kV")
cap(xs["C3"], "C3", "22 + 18 pF", "in parallel = 40 pF")
cap(xs["C5"], "C5", "22 + 18 pF", "in parallel = 40 pF")
cap(xs["C7"], "C7", "22 pF", "NP0, 1 kV")
A(f'<path d="M{xs["IN"]} {G} H{xs["OUT"]}" stroke="#222" stroke-width="3"/>')
A(f'<text x="{W/2}" y="{G+22}" text-anchor="middle" font-size="12" fill="#55606e">ground = copper-clad board / metal box, connected to both SO-239 bodies</text>')

# ---------- coil detail ----------
bx, by = 40, 370
A(f'<rect x="{bx}" y="{by}" width="470" height="350" rx="8" fill="#fbf7ef" stroke="#d8c7a3" stroke-width="1.5"/>')
A(f'<text x="{bx+20}" y="{by+28}" font-size="16" font-weight="bold">How to wind L2, L4, L6 (air core)</text>')
# drill bit
A(f'<rect x="{bx+60}" y="{by+95}" width="330" height="36" fill="#c4c9cf" stroke="#8a8f96"/>')
A(f'<text x="{bx+225}" y="{by+232}" text-anchor="middle" font-size="12" fill="#55606e">6 mm drill bit (form, removed afterwards)</text>')
cx0 = bx + 170
for i in range(4):
    x = cx0 + i * 26
    A(f'<ellipse cx="{x}" cy="{by+113}" rx="8" ry="27" fill="none" stroke="#b8730a" stroke-width="5"/>')
A(f'<path d="M{cx0-8} {by+113} H{cx0-70} V{by+190}" stroke="#b8730a" stroke-width="5" fill="none"/>')
A(f'<path d="M{cx0+3*26+8} {by+113} H{cx0+3*26+70} V{by+190}" stroke="#b8730a" stroke-width="5" fill="none"/>')
A(f'<text x="{cx0-75}" y="{by+208}" text-anchor="middle" font-size="12">lead 5 mm</text>')
A(f'<text x="{cx0+3*26+75}" y="{by+208}" text-anchor="middle" font-size="12">lead 5 mm</text>')
A(f'<path d="M{cx0-8} {by+70} H{cx0+3*26+8}" stroke="#1f5fa8" stroke-width="1.5"/>')
A(f'<path d="M{cx0-8} {by+64} V{by+76} M{cx0+3*26+8} {by+64} V{by+76}" stroke="#1f5fa8" stroke-width="1.5"/>')
A(f'<text x="{cx0+39}" y="{by+60}" text-anchor="middle" font-size="12" fill="#1f5fa8" font-weight="bold">length: L2/L6 8 mm, L4 6.5 mm</text>')
lines = [
    "Wire: 1.0-1.3 mm bare or enamelled copper (or the core of",
    "1.5 mm2 house wire, insulation removed).",
    "4 turns on a 6 mm drill bit (inner diameter 6 mm).",
    "Spread the turns to the length above; less length = more nH.",
    "Scrape the enamel off the ends before soldering.",
]
for i, t in enumerate(lines):
    A(f'<text x="{bx+20}" y="{by+258+i*18}" font-size="12.5">{t}</text>')

# ---------- layout ----------
lx, ly = 540, 370
A(f'<rect x="{lx}" y="{ly}" width="820" height="350" rx="8" fill="#f4f7fa" stroke="#c9ced6" stroke-width="1.5"/>')
A(f'<text x="{lx+20}" y="{ly+28}" font-size="16" font-weight="bold">Build: top view on a copper-clad board (ground plane)</text>')
px0, py0, pw, ph = lx + 70, ly + 70, 680, 190
A(f'<rect x="{px0}" y="{py0}" width="{pw}" height="{ph}" rx="4" fill="#d9a066" stroke="#8a5a12" stroke-width="2"/>')
A(f'<text x="{px0+pw/2}" y="{py0+ph-12}" text-anchor="middle" font-size="12" fill="#5a3a0a">copper side up = GND (about 12 x 4 cm)</text>')
# end walls with SO-239
for x, t in ((px0 - 22, "IN"), (px0 + pw, "OUT")):
    A(f'<rect x="{x}" y="{py0-10}" width="22" height="{ph+20}" fill="#b98a55" stroke="#8a5a12" stroke-width="1.5"/>')
    A(f'<rect x="{x-6}" y="{py0+ph/2-26}" width="34" height="52" rx="4" fill="#c4c9cf" stroke="#55606e" stroke-width="1.5"/>')
    A(f'<text x="{x+11}" y="{py0-18}" text-anchor="middle" font-size="12" font-weight="bold">{t}</text>')
sy = py0 + ph / 2 - 20
nodes = [px0 + 40, px0 + 230, px0 + 450, px0 + 615]
A(f'<path d="M{px0} {sy} H{nodes[0]} M{nodes[3]} {sy} H{px0+pw}" stroke="#b08d2a" stroke-width="4"/>')
# coils
for (a, b), n in zip(zip(nodes, nodes[1:]), ("L2", "L4", "L6")):
    A(f'<path d="M{a} {sy} H{a+30} M{b-30} {sy} H{b}" stroke="#b8730a" stroke-width="4"/>')
    for i in range(4):
        x = a + 45 + i * ((b - a - 90) / 3)
        A(f'<ellipse cx="{x}" cy="{sy}" rx="7" ry="20" fill="none" stroke="#b8730a" stroke-width="4"/>')
    A(f'<text x="{(a+b)/2}" y="{sy-30}" text-anchor="middle" font-weight="bold" font-size="13">{n}</text>')
# shields between sections (optional)
for x in ((nodes[1]), (nodes[2])):
    pass
# caps from nodes to copper
for x, n in zip(nodes, ("C1", "C3", "C5", "C7")):
    A(f'<path d="M{x} {sy} V{sy+40}" stroke="#9aa0a6" stroke-width="3"/>')
    A(f'<circle cx="{x}" cy="{sy}" r="6" fill="#d8dde2" stroke="#555"/>')
    A(f'<ellipse cx="{x}" cy="{sy+52}" rx="16" ry="11" fill="#e8a33d" stroke="#8a5a12" stroke-width="1.5"/>')
    A(f'<path d="M{x} {sy+63} V{sy+78}" stroke="#9aa0a6" stroke-width="3"/>')
    A(f'<circle cx="{x}" cy="{sy+80}" r="5" fill="#8a5a12"/>')
    A(f'<text x="{x+22}" y="{sy+56}" font-size="12" font-weight="bold">{n}</text>')
A(f'<text x="{px0+pw/2}" y="{py0+18}" text-anchor="middle" font-size="11.5" fill="#5a3a0a">grey dots = junctions held in the air by the leads (no holes needed)</text>')
lt = [
    "Capacitors stand up: one lead soldered straight to the copper (dark dot), the other to the coil junction.",
    "Leads as short as possible (3-5 mm). C3 and C5 are two capacitors side by side (22 pF + 18 pF).",
    "Keep the coils in one line, about 1 cm apart. A closed metal or copper-clad box is better (no RF leakage).",
]
for i, t in enumerate(lt):
    A(f'<text x="{lx+20}" y="{ly+282+i*17}" font-size="12">{t}</text>')

# ---------- notes ----------
ny = 750
A(f'<rect x="40" y="{ny}" width="{W-80}" height="330" rx="8" fill="#fafbfc" stroke="#c9ced6" stroke-width="1.5"/>')
notes = [
    ("b", "Parts"),
    ("", "6 x 22 pF and 2 x 18 pF ceramic NP0 (C0G), 500 V or more (1 kV best).  Do NOT use common Y5V/Z5U discs: they heat and drift."),
    ("", "Silver-mica or 'porcelain' RF capacitors also work.  About 50 cm of 1 mm copper wire.  2 x SO-239 panel jacks.  Copper-clad board or metal box."),
    ("b", "Expected performance"),
    ("", "Passband 144-148 MHz: loss under 0.3 dB, SWR under 1.4.  2nd harmonic 290 MHz: about -50 dB.  3rd harmonic 435 MHz: -60 dB or better (limited by the build)."),
    ("b", "Test before transmitting through it"),
    ("", "1. With a NanoVNA (best): S21 flat to about 155 MHz, S11 under -15 dB at 145 MHz.  Stretch or squeeze the coils to adjust."),
    ("", "2. Without a VNA: UV-5R on LOW -> SWR/power meter -> filter -> 50 ohm dummy load (or a good antenna).  SWR must be under 1.5 at 145 MHz."),
    ("", "   If the SWR is high: squeeze L4 a little, or spread L2/L6, and measure again.  Then put the Mirage in the line and check that the filter stays cool."),
    ("b", "Station"),
    ("", "UV-5R (LOW, 1 W) -> Mirage B23A (SSB/FM on FM) -> this filter -> SWR meter -> antenna.  Mirage on 13.8 V from the S-360-12 (fuse 10 A)."),
    ("", "Values: Chebyshev 0.1 dB ripple, n = 7, fc 160 MHz: C1 = C7 = 23.5 pF, C3 = C5 = 41.7 pF, L2 = L6 = 70.8 nH, L4 = 78.3 nH."),
]
y = ny + 28
for k, t in notes:
    fw = ' font-weight="bold"' if k == "b" else ''
    A(f'<text x="60" y="{y}" font-size="13"{fw}>{t}</text>')
    y += 25
A('</svg>')
open(sys.argv[1], "w").write("\n".join(o) + "\n")
