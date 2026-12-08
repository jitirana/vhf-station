#!/usr/bin/env python3
# Two drawings for the 70 cm (UHF) station: quarter-wave ground plane for 439.650 MHz,
# and the station wiring (UV-5R straight to the antenna, no Mirage, no 2 m filter).
import math
import sys

FREQ_MHZ = 439.650
QUARTER_CM = 29979.2458 / FREQ_MHZ / 4          # free-space quarter wave
RADIATOR_CM = round(QUARTER_CM * 0.95, 1)        # end effect of a 2-4 mm rod
RADIAL_CM = round(QUARTER_CM * 1.03, 1)
CUT_CM = round(RADIATOR_CM + 1.5, 1)


def cm(v):
    return f"{v:.1f}".replace(".", ",")


def svg(W, H, title):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            'font-family="Arial, Helvetica, sans-serif" font-size="14">',
            f'<title>{title}</title>', f'<rect width="{W}" height="{H}" fill="#ffffff"/>']


def notes(o, x, y, w, h, items, lh=24):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fafbfc" stroke="#c9ced6" stroke-width="1.5"/>')
    yy = y + 28
    for k, t in items:
        fw = ' font-weight="bold"' if k == "b" else ''
        o.append(f'<text x="{x+20}" y="{yy}" font-size="13"{fw}>{t}</text>')
        yy += lh


# ===================== antenna =====================
W, H = 1400, 985
o = svg(W, H, "Antena ground plane de 70 cm")
A = o.append
A(f'<text x="{W/2}" y="40" text-anchor="middle" font-size="21" font-weight="bold">Antena ground plane de 1/4 de onda para 70 cm (439,650 MHz) - vista lateral</text>')
A(f'<text x="{W/2}" y="64" text-anchor="middle" font-size="13" fill="#55606e">Mesma construção da antena de 2 m, só que 3 vezes menor: irradiante no pino central do SO-239, 4 radiais a 45° para baixo, ~50 ohms.</text>')

S = 20                       # 1 cm = 20 px (the antenna is small)
fx, fy = 470, 470
rad_len, radi_len = RADIATOR_CM * S, RADIAL_CM * S
# mast and bracket
A(f'<rect x="{fx-14}" y="{fy+60}" width="28" height="330" fill="#c4c9cf" stroke="#8a8f96"/>')
A(f'<text x="{fx-20}" y="{fy+330}" text-anchor="end" font-size="13" fill="#55606e" stroke="#ffffff" stroke-width="4" paint-order="stroke">mastro (metal ou PVC)</text>')
A(f'<path d="M{fx-60} {fy+12} H{fx+60} V{fy+24} H{fx+20} V{fy+110} H{fx-20} V{fy+24} H{fx-60} Z" fill="#9aa3ab" stroke="#55606e" stroke-width="1.5"/>')
for yy in (fy + 70, fy + 100):
    A(f'<path d="M{fx-26} {yy} H{fx+26}" stroke="#55606e" stroke-width="5" stroke-linecap="round"/>')
A(f'<text x="{fx-105}" y="{fy+70}" text-anchor="end" font-size="12">cantoneira de alumínio,</text>')
A(f'<text x="{fx-105}" y="{fy+86}" text-anchor="end" font-size="12">2 grampos U no mastro</text>')
# flange
A(f'<rect x="{fx-26}" y="{fy-6}" width="52" height="12" fill="#d0d4d8" stroke="#55606e" stroke-width="1.5"/>')
A(f'<rect x="{fx-11}" y="{fy+6}" width="22" height="26" fill="#b8bcc2" stroke="#55606e"/>')
# radiator
top = fy - 6 - rad_len
A(f'<path d="M{fx} {fy-6} V{top}" stroke="#b08d2a" stroke-width="6" stroke-linecap="round"/>')
A(f'<path d="M{fx+60} {fy-6} V{top}" stroke="#1f5fa8" stroke-width="1.5"/>')
A(f'<path d="M{fx+52} {fy-6} H{fx+68} M{fx+52} {top} H{fx+68}" stroke="#1f5fa8" stroke-width="1.5"/>')
A(f'<text x="{fx+75}" y="{fy-6-rad_len/2}" font-size="16" font-weight="bold" fill="#1f5fa8">{cm(RADIATOR_CM)} cm</text>')
A(f'<text x="{fx+75}" y="{fy-6-rad_len/2+20}" font-size="12" fill="#1f5fa8">irradiante (corte em {cm(CUT_CM)} cm</text>')
A(f'<text x="{fx+75}" y="{fy-6-rad_len/2+36}" font-size="12" fill="#1f5fa8">e apare de 2 em 2 mm)</text>')
A(f'<text x="{fx+12}" y="{top+4}" font-size="12" stroke="#ffffff" stroke-width="5" paint-order="stroke">ponta arredondada ou com tampinha</text>')
# radials
c = math.cos(math.radians(45))
for sgn in (-1, 1):
    A(f'<path d="M{fx+sgn*22} {fy} L{fx+sgn*radi_len*c} {fy+radi_len*c}" stroke="#7d868e" stroke-width="5" stroke-linecap="round"/>')
    A(f'<path d="M{fx} {fy+2} L{fx+sgn*radi_len*c*0.35} {fy+radi_len*c}" stroke="#a9b0b7" stroke-width="4" stroke-linecap="round" stroke-dasharray="10 5"/>')
x2, y2 = fx + radi_len * c, fy + radi_len * c
A(f'<text x="{(fx+x2)/2+30}" y="{(fy+y2)/2-6}" font-size="16" font-weight="bold" fill="#55606e">{cm(RADIAL_CM)} cm</text>')
A(f'<text x="{(fx+x2)/2+30}" y="{(fy+y2)/2+12}" font-size="12" fill="#55606e">4 radiais, 45° para baixo</text>')
A(f'<path d="M{fx+130} {fy} A130 130 0 0 1 {fx+130*c} {fy+130*c}" stroke="#d62728" stroke-width="1.5" fill="none"/>')
A(f'<path d="M{fx+26} {fy} H{fx+150}" stroke="#d62728" stroke-width="1" stroke-dasharray="4 3"/>')
A(f'<text x="{fx+140}" y="{fy+50}" font-size="13" font-weight="bold" fill="#d62728">45</text>')
# coax
A(f'<path d="M{fx} {fy+32} C{fx+40} {fy+60} {fx+30} {fy+150} {fx+20} {fy+200} V{fy+390}" stroke="#222" stroke-width="6" fill="none"/>')
A(f'<text x="{fx+36}" y="{fy+300}" font-size="12" stroke="#ffffff" stroke-width="4" paint-order="stroke">coaxial de baixa perda, o mais curto possível</text>')
# scale bar
A(f'<path d="M80 {fy+380} H{80+10*S}" stroke="#222" stroke-width="3"/>')
A(f'<path d="M80 {fy+372} V{fy+388} M{80+10*S} {fy+372} V{fy+388}" stroke="#222" stroke-width="2"/>')
A(f'<text x="{80+5*S}" y="{fy+366}" text-anchor="middle" font-size="12">10 cm (escala)</text>')

# comparison with the 2 m antenna
dx, dy = 1050, 130
A(f'<rect x="{dx-230}" y="{dy-40}" width="460" height="250" rx="8" fill="#f4f7fa" stroke="#c9ced6" stroke-width="1.5"/>')
A(f'<text x="{dx}" y="{dy-12}" text-anchor="middle" font-size="15" font-weight="bold">Medidas: 2 m x 70 cm</text>')
rows = [("", "2 m (145 MHz)", "70 cm (439,65 MHz)"),
        ("1/4 de onda", "51,7 cm", f"{cm(QUARTER_CM)} cm"),
        ("irradiante", "49 cm", f"{cm(RADIATOR_CM)} cm"),
        ("corte inicial", "51 cm", f"{cm(CUT_CM)} cm"),
        ("radiais", "52 cm", f"{cm(RADIAL_CM)} cm"),
        ("passo do ajuste", "5 mm", "2 mm")]
for i, (a, b, d) in enumerate(rows):
    fw = ' font-weight="bold"' if i == 0 else ''
    yy = dy + 22 + i * 30
    A(f'<text x="{dx-210}" y="{yy}" font-size="13"{fw}>{a}</text>')
    A(f'<text x="{dx-30}" y="{yy}" font-size="13" text-anchor="middle"{fw}>{b}</text>')
    A(f'<text x="{dx+130}" y="{yy}" font-size="13" text-anchor="middle"{fw}>{d}</text>')

# coax loss box
ex_, ey_ = 1050, 470
A(f'<rect x="{ex_-230}" y="{ey_-50}" width="460" height="250" rx="8" fill="#fbf7ef" stroke="#d8c7a3" stroke-width="1.5"/>')
A(f'<text x="{ex_}" y="{ey_-22}" text-anchor="middle" font-size="15" font-weight="bold">Perda do coaxial em 440 MHz (por 10 m)</text>')
for i, (t, l) in enumerate([("RG-58", "~3,5 dB (metade da potência!)"), ("RG-8X", "~2,2 dB"),
                            ("RG-213", "~1,6 dB"), ("LMR-400", "~0,9 dB")]):
    A(f'<text x="{ex_-200}" y="{ey_+12+i*24}" font-size="13" font-weight="bold">{t}</text>')
    A(f'<text x="{ex_-80}" y="{ey_+12+i*24}" font-size="13">{l}</text>')
for i, t in enumerate(["Em UHF o cabo perde 2-3 vezes mais que em 2 m.",
                       "Com os 4-5 W do UV-5R: até ~8 m RG-8X;",
                       "mais que isso, RG-213 ou LMR-400.",
                       "Conectores N ou PL-259 bem montados; vede tudo."]):
    A(f'<text x="{ex_-200}" y="{ey_+120+i*20}" font-size="12.5" fill="#55606e">{t}</text>')

notes(o, 40, 890, W - 80, 80, [
    ("b", "Ajuste: UV-5R em LOW -> medidor de ROE que cubra 430-440 MHz (ou NanoVNA) -> antena, já no lugar definitivo"),
    ("", f"Comece com {cm(CUT_CM)} cm.  Meça na frequência em que o rádio TRANSMITE (entrada da repetidora).  ROE menor abaixo dela = irradiante comprido: corte 2 mm.  Meta: ROE abaixo de 1,5."),
], lh=24)
A('</svg>')
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(o) + "\n")


# ===================== station =====================
W, H = 1400, 620
o = svg(W, H, "Ligações da estação UHF")
A = o.append
A(f'<text x="{W/2}" y="40" text-anchor="middle" font-size="21" font-weight="bold">Estação UHF (70 cm): UV-5R direto para a antena, via repetidora 439,650 MHz</text>')
A(f'<text x="{W/2}" y="64" text-anchor="middle" font-size="13" fill="#55606e">Caminho separado da estação de 2 m: o Mirage B23A e o filtro de 2 m NÃO entram aqui.</text>')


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


by = 200
box(60, by, 190, 90, "Baofeng UV-5R", "canal da repetidora", "HIGH ~4 W / LOW ~1 W")
box(400, by, 190, 90, "Medidor ROE", "faixa 430-440 MHz", "(ou NanoVNA no ajuste)", "#f1ecfa", "#6d3fc0")
box(780, by + 170, 200, 80, "Protetor de surto", "centelhador coaxial", "(até 500 MHz ou mais)", "#fdecec", "#c0392b")
mx = 1150
A(f'<rect x="{mx-8}" y="150" width="16" height="240" fill="#c4c9cf" stroke="#8a8f96"/>')
A(f'<path d="M{mx} 150 V100" stroke="#b08d2a" stroke-width="5"/>')
A(f'<path d="M{mx} 150 L{mx-32} 182 M{mx} 150 L{mx+32} 182 M{mx} 152 L{mx-12} 182 M{mx} 152 L{mx+12} 182" stroke="#7d868e" stroke-width="4"/>')
A(f'<text x="{mx+30}" y="118" font-weight="bold">Antena 70 cm</text>')
A(f'<text x="{mx+30}" y="136" font-size="12">ground plane, alta e</text>')
A(f'<text x="{mx+30}" y="152" font-size="12">com visada para a repetidora</text>')

coax(f"M250 {by+45} H400", "jumper SMA macho", 325, by + 30)
A(f'<text x="325" y="{by+68}" text-anchor="middle" font-size="12" fill="#333">para PL-259 (curto)</text>')
coax(f"M590 {by+45} H680 V{by+210} H780", "coaxial principal", 688, by + 120, "start")
A(f'<text x="688" y="{by+136}" font-size="11" fill="#55606e">RG-8X até ~8 m,</text>')
A(f'<text x="688" y="{by+151}" font-size="11" fill="#55606e">RG-213 / LMR-400 se maior</text>')
coax(f"M980 {by+210} H{mx+40} V190 L{mx+5} 160")
A(f'<text x="1000" y="{by+232}" font-size="11" fill="#55606e">para a antena (com pingadeira)</text>')
# ground
gy = 500
A(f'<path d="M700 {gy} H1300" stroke="#2f7d4f" stroke-width="6"/>')
A(f'<path d="M880 {by+250} V{gy} M{mx} 390 V{gy}" stroke="#2f7d4f" stroke-width="3" stroke-dasharray="7 4"/>')
A(f'<text x="1300" y="{gy+24}" text-anchor="end" font-size="12" font-weight="bold" fill="#2f7d4f">mesmo barramento e haste de terra da estação de 2 m</text>')

notes(o, 40, 540, W - 80, 70, [
    ("", "Não passe o UHF pelo Mirage B23A (só 2 m) nem pelo filtro de 2 m (corte em 160 MHz: bloqueia 440 MHz e devolve a potência ao rádio)."),
    ("", "Use LOW sempre que a repetidora abrir bem; HIGH só se precisar.  Fonte: a própria bateria ou o eliminador de bateria do UV-5R."),
], lh=22)
A('</svg>')
open(sys.argv[2], "w", encoding="utf-8").write("\n".join(o) + "\n")
