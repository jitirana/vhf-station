#!/usr/bin/env python3
# Low-cost PVC mounting for the 70 cm Yagi (tools/yagi70.py): electrical-conduit boom,
# elements through the boom, driven element in a straight PVC conduit box ("condulete C")
# with two terminal-strip connectors, and a "condulete T" on top of the mast.
import sys

OUT = sys.argv[1]
sys.argv = sys.argv[:1] + ["/dev/null", "/dev/null"]  # yagi70 draws on import
from yagi70 import ELEMENTS  # noqa: E402

W, H = 1400, 1270
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     'font-family="Arial, Helvetica, sans-serif" font-size="14">',
     '<title>Fixação da Yagi de 70 cm em PVC</title>', f'<rect width="{W}" height="{H}" fill="#ffffff"/>']
A = o.append

PVC, PVC_S = "#e9eef2", "#7f8c99"       # grey conduit
ROD, DRV = "#b08d2a", "#1f5fa8"
BRASS = "#d9b44a"


def t(x, y, s, size=12, anchor="start", fill="#222", bold=False, halo=False):
    fw = ' font-weight="bold"' if bold else ''
    h = ' stroke="#ffffff" stroke-width="4" paint-order="stroke"' if halo else ''
    A(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{fw}{h}>{s}</text>')


def panel(x, y, w, h, title, sub=""):
    A(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fafbfc" stroke="#c9ced6" stroke-width="1.5"/>')
    t(x + w / 2, y + 26, title, 15, "middle", bold=True)
    if sub:
        t(x + w / 2, y + 44, sub, 12, "middle", "#55606e")


def ziptie_x(cx, cy, r=16):
    for a in ("-1", "1"):
        A(f'<path d="M{cx-r} {cy+int(a)*r} L{cx+r} {cy-int(a)*r}" stroke="#111" stroke-width="5" stroke-linecap="round"/>')


t(W / 2, 38, "Fixação da Yagi de 70 cm só com PVC (eletroduto, condulete e abraçadeiras)", 21, "middle", bold=True)
t(W / 2, 62, "Nenhum metal na gôndola: as medidas da Yagi supõem gôndola isolante.  "
  "Elementos na VERTICAL, atravessando o centro da gôndola.", 13, "middle", "#55606e")

# ===================== overview =====================
panel(30, 80, W - 60, 400, "Visão geral (de lado)")
S, by, rx = 0.8, 300, 400                  # scale px/mm, boom line, reflector x
x_t = rx - 250 * S                         # condulete T at the mast
x_end = rx + 486 * S + 40
A(f'<rect x="{x_t-20}" y="{by-11}" width="{x_end-x_t+20}" height="22" rx="3" fill="{PVC}" stroke="{PVC_S}" stroke-width="1.5"/>')
# condulete T
A(f'<rect x="{x_t-34}" y="{by-22}" width="68" height="44" rx="6" fill="#d5dde4" stroke="{PVC_S}" stroke-width="2"/>')
A(f'<rect x="{x_t-14}" y="{by+22}" width="28" height="60" fill="{PVC}" stroke="{PVC_S}" stroke-width="1.5"/>')
A(f'<rect x="{x_t-18}" y="{by+70}" width="36" height="96" fill="#c4c9cf" stroke="#8a8f96"/>')
A(f'<rect x="{x_t-21}" y="{by+76}" width="42" height="10" rx="3" fill="#8a8f96"/>')
t(x_t, by - 34, "condulete T (C)", 12, "middle", bold=True)
t(x_t - 30, by + 130, "mastro", 12, "end", "#55606e")
# elements
x_c = rx + 89 * S
A(f'<rect x="{x_c-50}" y="{by-22}" width="100" height="44" rx="6" fill="#d5dde4" stroke="{PVC_S}" stroke-width="2"/>')
t(x_c, by + 60, "condulete C (B)", 12, "middle", bold=True, halo=True)
for name, l, x in ELEMENTS:
    ex = rx + x * S
    col = DRV if name == "Excitado" else ROD
    if name == "Excitado":
        A(f'<path d="M{ex} {by-l/2*S} V{by-6} M{ex} {by+6} V{by+l/2*S}" stroke="{col}" stroke-width="4" stroke-linecap="round"/>')
    else:
        A(f'<path d="M{ex} {by-l/2*S} V{by+l/2*S}" stroke="{col}" stroke-width="4" stroke-linecap="round"/>')
        ziptie_x(ex, by, 9)
    t(ex, by - l / 2 * S - 8, name, 12, "middle", col, True)
t(rx + 300 * S, by + 168, "(A) cada elemento atravessa a gôndola e é travado com 2 abraçadeiras em X", 12, "middle", "#55606e")
# coax
A(f'<path d="M{x_c-30} {by+22} C{x_c-40} {by+40} {x_c-80} {by+18} {x_c-110} {by+18} H{x_t+30} '
  f'C{x_t+20} {by+30} {x_t+22} {by+60} {x_t+22} {by+165}" stroke="#222" stroke-width="5" fill="none"/>')
t((x_t + rx) / 2, by + 75, "coaxial por baixo da gôndola, para trás", 11, "middle", halo=True)
# arrow
A(f'<path d="M{x_end+10} {by} H{x_end+60}" stroke="#d62728" stroke-width="4"/>')
A(f'<path d="M{x_end+60} {by-11} L{x_end+80} {by} L{x_end+60} {by+11} Z" fill="#d62728"/>')
t(x_end + 45, by - 20, "para Orós", 13, "middle", "#d62728", True)
t(x_end + 6, by + 34, "tampão na ponta", 11, "start", "#55606e")
# dimension 250
A(f'<path d="M{x_t} {by+150} H{rx}" stroke="#1f5fa8" stroke-width="1.2"/>')
A(f'<path d="M{x_t} {by+142} V{by+158} M{rx} {by+142} V{by+158}" stroke="#1f5fa8" stroke-width="1.5"/>')
t((x_t + rx) / 2, by + 144, "250 mm", 12, "middle", "#1f5fa8", True)
t(1060, 140, "Gôndola: eletroduto de PVC rígido", 12, bold=True)
t(1060, 156, "3/4\" (~80 cm), pintado ou", 12)
t(1060, 172, "cinza/preto (resiste ao sol)", 12)

# ===================== detail A: element through the boom =====================
px, py, pw, ph = 30, 500, 430, 470
panel(px, py, pw, ph, "(A) Diretor e refletor na gôndola", "vista de lado e corte")
cx, cy = px + 150, py + 250
A(f'<rect x="{cx-110}" y="{cy-22}" width="220" height="44" fill="{PVC}" stroke="{PVC_S}" stroke-width="2"/>')
A(f'<path d="M{cx} {cy-180} V{cy+180}" stroke="{ROD}" stroke-width="7" stroke-linecap="round"/>')
ziptie_x(cx, cy, 30)
A(f'<rect x="{cx-7}" y="{cy-6}" width="14" height="12" fill="#ffffff" stroke="#d62728" stroke-width="1.5"/>')
t(cx + 40, cy - 120, "marque o meio da vareta", 12)
t(cx + 40, cy - 105, "com fita e centralize", 12)
A(f'<path d="M{cx+38} {cy-110} L{cx+10} {cy-6}" stroke="#d62728" stroke-width="1"/>')
t(cx - 120, cy + 60, "2 abraçadeiras de nylon", 12, bold=True, halo=True)
t(cx - 120, cy + 75, "PRETAS, cruzadas em X", 12, bold=True, halo=True)
t(cx - 120, cy + 95, "(apertadas com alicate)", 12, halo=True)
t(cx - 120, cy + 125, "silicone nos dois furos", 12, halo=True)
t(cx - 120, cy + 140, "(não entra água no cano)", 12, halo=True)
# section
sx, sy = px + 345, py + 250
A(f'<circle cx="{sx}" cy="{sy}" r="34" fill="{PVC}" stroke="{PVC_S}" stroke-width="3"/>')
A(f'<circle cx="{sx}" cy="{sy}" r="27" fill="#ffffff" stroke="{PVC_S}" stroke-width="1.5"/>')
A(f'<path d="M{sx} {sy-90} V{sy+90}" stroke="{ROD}" stroke-width="7" stroke-linecap="round"/>')
t(sx, sy - 105, "corte", 12, "middle", "#55606e", True)
t(sx, sy + 115, "furo de 3 mm", 12, "middle")
t(sx, sy + 130, "nas duas paredes,", 12, "middle")
t(sx, sy + 145, "bem no centro", 12, "middle")
t(px + pw / 2, py + ph - 18, "Furo justo (broca = bitola da vareta). Uma gota de epóxi também serve.", 11.5, "middle", "#55606e")

# ===================== detail B: driven element in condulete C =====================
px, py, pw, ph = 485, 500, 430, 470
panel(px, py, pw, ph, "(B) Excitado no condulete C", "tampa retirada, visto de frente")
cx, cy = px + 200, py + 250
A(f'<rect x="{cx-170}" y="{cy-20}" width="45" height="40" fill="{PVC}" stroke="{PVC_S}" stroke-width="1.5"/>')
A(f'<rect x="{cx+125}" y="{cy-20}" width="45" height="40" fill="{PVC}" stroke="{PVC_S}" stroke-width="1.5"/>')
A(f'<rect x="{cx-130}" y="{cy-80}" width="260" height="160" rx="12" fill="#d5dde4" stroke="{PVC_S}" stroke-width="2.5"/>')
t(cx - 150, cy + 40, "gôndola", 11, "middle", "#55606e")
t(cx + 150, cy + 40, "gôndola", 11, "middle", "#55606e")
# rods (drawn first: they go inside the terminals)
A(f'<path d="M{cx} {cy-170} V{cy-38}" stroke="{DRV}" stroke-width="6" stroke-linecap="round"/>')
A(f'<path d="M{cx} {cy+38} V{cy+150}" stroke="{DRV}" stroke-width="6" stroke-linecap="round"/>')
# two single terminals (cut from a strip), vertical
for y0, lbl in ((cy - 46, "borne 1"), (cy + 10, "borne 2")):
    A(f'<rect x="{cx-12}" y="{y0}" width="24" height="36" rx="3" fill="{BRASS}" stroke="#8a6d1a" stroke-width="1.5"/>')
    for k in (9, 27):
        A(f'<circle cx="{cx}" cy="{y0+k}" r="4.5" fill="#ffffff" stroke="#8a6d1a" stroke-width="1.5"/>')
        A(f'<path d="M{cx-3} {y0+k} H{cx+3}" stroke="#8a6d1a" stroke-width="1.5"/>')
    t(cx - 18, y0 + 22, lbl, 11, "end", "#8a6d1a", True)
t(cx + 14, cy - 140, "metade de cima", 12, "start", DRV, True)
t(cx + 14, cy - 125, "sai por furo na tampa", 11, "start", DRV)
t(cx - 14, cy + 115, "metade de baixo", 12, "end", DRV, True)
t(cx - 14, cy + 130, "sai por furo no fundo", 11, "end", DRV)
# gap
A(f'<path d="M{cx-40} {cy-10} H{cx-18} M{cx-40} {cy+10} H{cx-18}" stroke="#d62728" stroke-width="1.2"/>')
t(cx - 44, cy + 4, "vão 10 mm", 11, "end", "#d62728", True)
# coax: core into bottom end of borne 1, braid into top end of borne 2
A(f'<path d="M{cx+40} {cy+78} C{cx+40} {cy+40} {cx+30} {cy} {cx+6} {cy-2}" stroke="{ROD}" stroke-width="2.5" fill="none"/>')
A(f'<path d="M{cx+60} {cy+78} C{cx+60} {cy+40} {cx+40} {cy+6} {cx+6} {cy+6}" stroke="#9aa0a6" stroke-width="3" fill="none"/>')
A(f'<rect x="{cx+36}" y="{cy+78}" width="30" height="30" fill="#222"/>')
A(f'<path d="M{cx+51} {cy+108} V{cy+122} C{cx+51} {cy+135} {cx+70} {cy+138} {cx+90} {cy+138} H{cx+190}" stroke="#222" stroke-width="7" fill="none"/>')
t(cx + 72, cy - 20, "vivo -> borne 1", 11, "start", "#8a6d1a", True)
t(cx + 72, cy - 5, "malha -> borne 2", 11, "start", "#55606e", True)
t(cx + 76, cy + 100, "coaxial entra por furo", 11)
t(cx + 76, cy + 114, "no fundo + silicone", 11)
t(px + 18, py + ph - 50, "Corte 2 bornes da barra de conectores (sindal). Cada metade entra por uma ponta", 11.5)
t(px + 18, py + ph - 34, "do borne; o fio do coaxial, pela outra. Metade = 157 mm da ponta até o vão.", 11.5)
t(px + 18, py + ph - 18, "Feche a tampa com a borracha e silicone; ferrites no coaxial logo na saída.", 11.5)

# ===================== detail C: condulete T on the mast =====================
px, py, pw, ph = 940, 500, 430, 470
panel(px, py, pw, ph, "(C) Condulete T no topo do mastro", "vista de lado")
cx, cy = px + 215, py + 150
A(f'<rect x="{cx-190}" y="{cy-16}" width="140" height="32" fill="{PVC}" stroke="{PVC_S}" stroke-width="1.5"/>')
A(f'<rect x="{cx+50}" y="{cy-16}" width="40" height="32" fill="{PVC}" stroke="{PVC_S}" stroke-width="1.5"/>')
A(f'<rect x="{cx+88}" y="{cy-19}" width="14" height="38" rx="3" fill="#7f8c99"/>')
A(f'<rect x="{cx-55}" y="{cy-34}" width="110" height="68" rx="10" fill="#d5dde4" stroke="{PVC_S}" stroke-width="2.5"/>')
t(cx, cy + 5, "condulete T", 13, "middle", bold=True)
t(cx - 120, cy - 26, "gôndola (para a frente)", 11, "middle", "#55606e")
t(cx + 100, cy - 28, "tampão", 11, "middle", "#55606e")
# stub and mast
A(f'<rect x="{cx-16}" y="{cy+34}" width="32" height="180" fill="{PVC}" stroke="{PVC_S}" stroke-width="1.5"/>')
A(f'<rect x="{cx-22}" y="{cy+90}" width="44" height="140" fill="#c4c9cf" stroke="#8a8f96" stroke-width="1.5"/>')
A(f'<path d="M{cx-8} {cy+90} V{cy+122} M{cx+8} {cy+90} V{cy+122}" stroke="#55606e" stroke-width="2"/>')
A(f'<rect x="{cx-27}" y="{cy+100}" width="54" height="14" rx="4" fill="#8a8f96" stroke="#55606e"/>')
A(f'<circle cx="{cx+32}" cy="{cy+107}" r="5" fill="#55606e"/>')
t(cx - 30, cy + 60, "toco de eletroduto 3/4\"", 11, "end")
t(cx - 30, cy + 74, "entra ~10 cm no mastro", 11, "end")
t(cx + 44, cy + 98, "abraçadeira rosca sem fim", 11, bold=True)
t(cx + 44, cy + 112, "(inox) sobre 2 cortes de", 11)
t(cx + 44, cy + 126, "serra de 3 cm no mastro", 11)
t(cx + 30, cy + 190, "mastro: cano galvanizado", 11)
t(cx + 30, cy + 204, "3/4\" ou 1\" (folga: fita isolante)", 11)
t(px + 18, py + ph - 50, "Afrouxe a abraçadeira para girar a antena no ajuste fino; aperte e", 11.5)
t(px + 18, py + ph - 34, "marque a posição com tinta.  Um parafuso passante no toco impede", 11.5)
t(px + 18, py + ph - 18, "que ela gire com o vento depois do ajuste final.", 11.5)

# ===================== material =====================
A(f'<rect x="30" y="990" width="{W-60}" height="265" rx="8" fill="#eef7ee" stroke="#9cc5a6" stroke-width="1.5"/>')
t(50, 1018, "Material (preços aproximados)", 14, bold=True)
items = [("1 barra de eletroduto de PVC rígido 3/4\" (usa ~1 m)", "R$ 15"),
         ("1 condulete 3/4\" tipo C (passagem reta) com tampa e borracha", "R$ 10"),
         ("1 condulete 3/4\" tipo T com tampa e borracha", "R$ 10"),
         ("2 tampões 3/4\" (ponta da frente e saída livre do T)", "R$ 4"),
         ("1 barra de conectores (sindal) 4 mm² — usa 2 bornes", "R$ 5"),
         ("Abraçadeiras de nylon PRETAS (pacote)", "R$ 8"),
         ("1 abraçadeira rosca sem fim inox para o mastro", "R$ 6"),
         ("Silicone neutro, fita isolante", "R$ 15")]
for i, (a, p) in enumerate(items):
    t(50, 1044 + i * 22, a, 12.5)
    t(640, 1044 + i * 22, p, 12.5, "end", bold=True)
t(50, 1044 + len(items) * 22 + 6, "Total: ~R$ 75 (fora as varetas e o coaxial)", 13, bold=True)
t(720, 1018, "Ordem de montagem", 14, bold=True)
steps = ["1. Corte a gôndola: um pedaço da frente e um de trás, encaixados no condulete C.",
         "2. Monte tudo no chão e meça as posições centro a centro a partir do refletor:",
         "    0 / 89 / 163 / 332 / 486 mm.  O mastro (T) fica 250 mm atrás do refletor.",
         "3. Fure a gôndola com os furos alinhados (risque uma linha reta antes).",
         "4. Passe os elementos, centralize, trave com as abraçadeiras e vede com silicone.",
         "5. Ligue o excitado nos bornes, feche o condulete C e prenda o coaxial.",
         "6. Confira com esquadro: todos os elementos paralelos e na vertical.",
         "7. Suba, aponte para ~44° na bússola, ajuste pelo ouvido e trave."]
for i, s in enumerate(steps):
    t(720, 1044 + i * 24, s, 12.5)
A('</svg>')
open(OUT, "w", encoding="utf-8").write("\n".join(o) + "\n")
