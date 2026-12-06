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
o = svg(W, H, "Antena ground plane de 2 m")
A = o.append
A(f'<text x="{W/2}" y="40" text-anchor="middle" font-size="21" font-weight="bold">Antena ground plane de 1/4 de onda para 2 m (145 MHz) - vista lateral</text>')
A(f'<text x="{W/2}" y="64" text-anchor="middle" font-size="13" fill="#55606e">Irradiante vertical no pino central do SO-239, 4 radiais nos parafusos da flange, inclinados 45° para baixo: ~50 ohms, ROE abaixo de 1,5 após o ajuste.</text>')

# scale: 1 cm = 8 px
S = 8
fx, fy = 470, 560            # SO-239 flange centre
rad_len, radi_len = 49 * S, 52 * S
# mast
A(f'<rect x="{fx-14}" y="{fy+60}" width="28" height="300" fill="#c4c9cf" stroke="#8a8f96"/>')
A(f'<text x="{fx-20}" y="{fy+300}" text-anchor="end" font-size="13" fill="#55606e" stroke="#ffffff" stroke-width="4" paint-order="stroke">mastro (metal ou PVC)</text>')
# bracket
A(f'<path d="M{fx-60} {fy+12} H{fx+60} V{fy+24} H{fx+20} V{fy+110} H{fx-20} V{fy+24} H{fx-60} Z" fill="#9aa3ab" stroke="#55606e" stroke-width="1.5"/>')
for yy in (fy + 70, fy + 100):
    A(f'<path d="M{fx-26} {yy} H{fx+26}" stroke="#55606e" stroke-width="5" stroke-linecap="round"/>')
A(f'<text x="{fx-105}" y="{fy+70}" text-anchor="end" font-size="12">cantoneira de alumínio,</text>')
A(f'<text x="{fx-105}" y="{fy+86}" text-anchor="end" font-size="12">2 grampos U no mastro</text>')
# flange
A(f'<rect x="{fx-26}" y="{fy-6}" width="52" height="12" fill="#d0d4d8" stroke="#55606e" stroke-width="1.5"/>')
A(f'<rect x="{fx-11}" y="{fy+6}" width="22" height="26" fill="#b8bcc2" stroke="#55606e"/>')
# radiator
A(f'<path d="M{fx} {fy-6} V{fy-6-rad_len}" stroke="#b08d2a" stroke-width="6" stroke-linecap="round"/>')
A(f'<path d="M{fx+60} {fy-6} V{fy-6-rad_len}" stroke="#1f5fa8" stroke-width="1.5"/>')
A(f'<path d="M{fx+52} {fy-6} H{fx+68} M{fx+52} {fy-6-rad_len} H{fx+68}" stroke="#1f5fa8" stroke-width="1.5"/>')
A(f'<text x="{fx+75}" y="{fy-6-rad_len/2}" font-size="16" font-weight="bold" fill="#1f5fa8">49 cm</text>')
A(f'<text x="{fx+75}" y="{fy-6-rad_len/2+20}" font-size="12" fill="#1f5fa8">irradiante (corte em 51 cm</text>')
A(f'<text x="{fx+75}" y="{fy-6-rad_len/2+36}" font-size="12" fill="#1f5fa8">e apare até a ROE mínima)</text>')
A(f'<text x="{fx+12}" y="{fy-6-rad_len+4}" font-size="12" stroke="#ffffff" stroke-width="5" paint-order="stroke">ponta arredondada ou com tampinha (segurança)</text>')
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
A(f'<text x="{(fx+x2)/2+30}" y="{(fy+y2)/2+12}" font-size="12" fill="#55606e">4 radiais, 45° para baixo</text>')
# 45 deg arc
A(f'<path d="M{fx+130} {fy} A130 130 0 0 1 {fx+130*c} {fy+130*c}" stroke="#d62728" stroke-width="1.5" fill="none"/>')
A(f'<path d="M{fx+26} {fy} H{fx+150}" stroke="#d62728" stroke-width="1" stroke-dasharray="4 3"/>')
A(f'<text x="{fx+140}" y="{fy+50}" font-size="13" font-weight="bold" fill="#d62728">45</text>')
# coax
A(f'<path d="M{fx} {fy+32} C{fx+40} {fy+60} {fx+30} {fy+150} {fx+20} {fy+200} V{fy+310}" stroke="#222" stroke-width="6" fill="none"/>')
A(f'<text x="{fx+36}" y="{fy+225}" font-size="12" stroke="#ffffff" stroke-width="4" paint-order="stroke">coaxial preso ao mastro</text>')
A(f'<text x="{fx+36}" y="{fy+241}" font-size="12" stroke="#ffffff" stroke-width="4" paint-order="stroke">a cada 30-40 cm, até a estação</text>')


# detail: coax connection (core and braid)
kx, ky = 40, 90
A(f'<rect x="{kx}" y="{ky}" width="300" height="420" rx="8" fill="#eef7ee" stroke="#9cc5a6" stroke-width="1.5"/>')
A(f'<text x="{kx+150}" y="{ky+26}" text-anchor="middle" font-size="15" font-weight="bold">Ligação do cabo</text>')
A(f'<text x="{kx+150}" y="{ky+44}" text-anchor="middle" font-size="12" fill="#55606e">corte da conexão, vista lateral</text>')
cx_ = kx + 150
# radiator
A(f'<path d="M{cx_} {ky+60} V{ky+130}" stroke="#b08d2a" stroke-width="6"/>')
A(f'<text x="{cx_+12}" y="{ky+90}" font-size="12" fill="#8a6d1a" font-weight="bold">irradiante</text>')
# flange + radials
A(f'<rect x="{cx_-50}" y="{ky+130}" width="100" height="12" fill="#d0d4d8" stroke="#55606e" stroke-width="1.5"/>')
A(f'<path d="M{cx_-46} {ky+136} L{cx_-120} {ky+200} M{cx_+46} {ky+136} L{cx_+120} {ky+200}" stroke="#7d868e" stroke-width="5" stroke-linecap="round"/>')
A(f'<text x="{cx_-128}" y="{ky+222}" font-size="12" fill="#55606e" font-weight="bold">radiais</text>')
# SO-239 body
A(f'<rect x="{cx_-20}" y="{ky+142}" width="40" height="40" fill="#c4c9cf" stroke="#55606e" stroke-width="1.5"/>')
A(f'<path d="M{cx_} {ky+130} V{ky+182}" stroke="#b08d2a" stroke-width="4"/>')
A(f'<text x="{cx_+26}" y="{ky+160}" font-size="11">SO-239</text>')
# PL-259
A(f'<rect x="{cx_-24}" y="{ky+186}" width="48" height="50" rx="4" fill="#9aa3ab" stroke="#55606e" stroke-width="1.5"/>')
A(f'<path d="M{cx_} {ky+182} V{ky+236}" stroke="#b08d2a" stroke-width="4"/>')
A(f'<text x="{cx_+30}" y="{ky+214}" font-size="11">PL-259 (rosqueia)</text>')
# coax
A(f'<rect x="{cx_-12}" y="{ky+236}" width="24" height="70" fill="#222"/>')
A(f'<path d="M{cx_-8} {ky+236} V{ky+306} M{cx_+8} {ky+236} V{ky+306}" stroke="#9aa0a6" stroke-width="3" stroke-dasharray="3 2"/>')
A(f'<path d="M{cx_} {ky+236} V{ky+306}" stroke="#b08d2a" stroke-width="3"/>')
A(f'<text x="{cx_+20}" y="{ky+266}" font-size="11">coaxial</text>')
lines_ = [("#8a6d1a", "Vivo (centro) -> pino central -> irradiante."),
          ("#55606e", "Malha -> corpo do PL-259 -> flange do"),
          ("#55606e", "SO-239 -> 4 radiais."),
          ("#222", "Com PL-259 nada é soldado na antena:"),
          ("#222", "só rosquear. Radiais NUNCA no vivo,"),
          ("#222", "irradiante NUNCA na flange/malha.")]
for i, (col, t) in enumerate(lines_):
    A(f'<text x="{kx+16}" y="{ky+332+i*15}" font-size="11.5" fill="{col}" font-weight="bold">{t}</text>')

# detail: SO-239 seen from above
dx, dy = 1050, 200
A(f'<rect x="{dx-210}" y="{dy-110}" width="420" height="360" rx="8" fill="#f4f7fa" stroke="#c9ced6" stroke-width="1.5"/>')
A(f'<text x="{dx}" y="{dy-82}" text-anchor="middle" font-size="15" font-weight="bold">Detalhe: SO-239 visto de cima</text>')
A(f'<rect x="{dx-60}" y="{dy-20}" width="120" height="120" rx="6" fill="#d0d4d8" stroke="#55606e" stroke-width="2"/>')
A(f'<circle cx="{dx}" cy="{dy+40}" r="26" fill="#e3e6ea" stroke="#55606e" stroke-width="2"/>')
A(f'<circle cx="{dx}" cy="{dy+40}" r="7" fill="#b08d2a"/>')
for hx, hy, ex, ey in ((-44, -4, -150, -60), (44, -4, 150, -60), (-44, 84, -150, 140), (44, 84, 150, 140)):
    A(f'<path d="M{dx+hx} {dy+hy+20} L{dx+ex} {dy+ey+40}" stroke="#7d868e" stroke-width="6" stroke-linecap="round"/>')
    A(f'<circle cx="{dx+hx}" cy="{dy+hy+20}" r="7" fill="#ffffff" stroke="#55606e" stroke-width="2"/>')
A(f'<text x="{dx}" y="{dy+205}" text-anchor="middle" font-size="12">radiais a 90° entre si, um em cada furo da flange:</text>')
A(f'<text x="{dx}" y="{dy+222}" text-anchor="middle" font-size="12">terminal olhal ou argola na vareta + parafuso M3, porca e arruela</text>')
A(f'<text x="{dx}" y="{dy+239}" text-anchor="middle" font-size="12">irradiante soldado no pino central (dourado)</text>')

# detail: weather sealing
ex_, ey_ = 1050, 640
A(f'<rect x="{ex_-210}" y="{ey_-70}" width="420" height="170" rx="8" fill="#fbf7ef" stroke="#d8c7a3" stroke-width="1.5"/>')
A(f'<text x="{ex_}" y="{ey_-44}" text-anchor="middle" font-size="15" font-weight="bold">Vedação contra chuva</text>')
for i, t in enumerate(["Silicone neutro sobre a solda do pino central.",
                       "Fita autofusão sobre a conexão PL-259 / SO-239,",
                       "e fita isolante preta por cima (proteção UV).",
                       "Deixe uma barriga no coaxial abaixo da antena (pingadeira).",
                       "Irradiante e radiais: vareta de latão, cobre ou alumínio de 2-4 mm."]):
    A(f'<text x="{ex_-190}" y="{ey_-16+i*20}" font-size="12.5">{t}</text>')

notes(o, 40, 880, W - 80, 250, [
    ("b", "Material (~R$ 30-50)"),
    ("", "1 SO-239 de painel com flange quadrada de 4 furos.  5 varetas de latão, cobre ou alumínio, 2-4 mm, ~55 cm cada (ou fio rígido de cobre de 2,5 mm²)."),
    ("", "4 parafusos M3, porcas, terminais olhal.  Cantoneira de alumínio + 2 grampos U.  Silicone, fita autofusão.  Coaxial com PL-259."),
    ("b", "Ajuste (UV-5R em LOW, direto no medidor de ROE - ainda sem o Mirage)"),
    ("", "1. Comece com o irradiante em 51 cm.  Meça a ROE em 144,0 / 145,5 / 147,5 MHz, com a antena no local definitivo, a 1-2 m ou mais de objetos metálicos."),
    ("", "2. Se a ROE for menor em 144,0 (ou abaixo da faixa), o irradiante está comprido: corte 5 mm e meça de novo.  Repita até o mínimo ficar perto de 145,5 MHz."),
    ("", "3. Meta: ROE abaixo de 1,5 em 144-148 MHz.  Incline os radiais mais para baixo (sobe a impedância) ou para cima (desce) para melhorar o mínimo."),
    ("b", "Em VHF a altura vale mais que a potência: antena o mais alta e livre possível.  Aterre o mastro e a malha no protetor de surto (veja o desenho da estação)."),
], lh=26)
A('</svg>')
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(o) + "\n")

# ===================== station =====================
W, H = 1400, 1080
o = svg(W, H, "Ligações da estação VHF")
A = o.append
A(f'<text x="{W/2}" y="40" text-anchor="middle" font-size="21" font-weight="bold">Estação VHF de 2 m: UV-5R + Mirage B23A + S-360-12 + filtro + antena</text>')
A(f'<text x="{W/2}" y="64" text-anchor="middle" font-size="13" fill="#55606e">Preto = coaxial (RF).  Vermelho/preto = 13,8 V DC.  Verde = terra.  UV-5R sempre em LOW (1 W) com o Mirage na linha.</text>')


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
box(60, by, 180, 90, "Baofeng UV-5R", "potência: LOW (1 W)", "SMA fêmea no rádio")
box(340, by, 200, 90, "Mirage B23A", "chave em FM, POWER ON", "PREAMP opcional", "#fff4e0", "#b46900")
box(640, by, 170, 90, "Filtro 2 m", "passa-baixa (montado)", "docs: lpf-2m", "#eef7ee", "#2f7d4f")
box(890, by, 170, 90, "Medidor ROE", "e potência (144 MHz)", "", "#f1ecfa", "#6d3fc0")
box(1150, by + 260, 190, 80, "Protetor de surto", "centelhador coaxial", "", "#fdecec", "#c0392b")
# antenna on mast
mx = 1245
A(f'<rect x="{mx-8}" y="120" width="16" height="230" fill="#c4c9cf" stroke="#8a8f96"/>')
A(f'<path d="M{mx} 120 V40" stroke="#b08d2a" stroke-width="5"/>')
A(f'<path d="M{mx} 120 L{mx-55} 175 M{mx} 120 L{mx+55} 175 M{mx} 122 L{mx-20} 175 M{mx} 122 L{mx+20} 175" stroke="#7d868e" stroke-width="4"/>')
A(f'<text x="{mx+30}" y="80" font-weight="bold">Antena</text>')
A(f'<text x="{mx+30}" y="98" font-size="12">ground plane, alta</text>')
A(f'<text x="{mx+30}" y="114" font-size="12">e desobstruída</text>')
A(f'<text x="{mx-14}" y="300" text-anchor="end" font-size="12" fill="#55606e">mastro</text>')

# coax runs
coax(f"M240 {by+45} H340", "SMA macho", 290, by + 30)
A(f'<text x="290" y="{by+68}" text-anchor="middle" font-size="12" fill="#333">para PL-259</text>')
A(f'<text x="342" y="{by-8}" font-size="11" font-weight="bold" fill="#b46900">ENTRADA</text>')
coax(f"M540 {by+45} H640", "jumper PL-259", 590, by + 30)
A(f'<text x="538" y="{by-8}" text-anchor="end" font-size="11" font-weight="bold" fill="#b46900">SAÍDA</text>')
coax(f"M810 {by+45} H890", "jumper", 850, by + 30)
coax(f"M1060 {by+45} H1110 V{by+300} H1150", "coaxial principal", 1118, by + 180, "start")
A(f'<text x="1118" y="{by+196}" font-size="11" fill="#55606e">RG-8X até 10 m,</text>')
A(f'<text x="1118" y="{by+211}" font-size="11" fill="#55606e">RG-213 / LMR-400 se maior</text>')
coax(f"M1340 {by+300} H1370 V340 H{mx+30} V180 L{mx+5} 135")
A(f'<text x="1362" y="{by+120}" text-anchor="end" font-size="11" fill="#55606e">para a antena</text>')
A(f'<text x="1362" y="{by+135}" text-anchor="end" font-size="11" fill="#55606e">(com pingadeira)</text>')

# power supply
py = 700
box(300, py, 260, 100, "Fonte S-360-12", "V.ADJ em 13,8 V (sem carga)", "fio terra da tomada no borne de terra", "#eef2f7", "#55606e")
# fuse and wires to Mirage
dc(f"M400 {py} V{by+190} H430 V{by+90}", "#d62728")
dc(f"M460 {py} V{by+210} H470 V{by+90}", "#222")
A(f'<rect x="383" y="{by+228}" width="34" height="16" rx="6" fill="#ffffff" stroke="#222" stroke-width="2"/>')
A(f'<text x="376" y="{by+232}" text-anchor="end" font-size="12" font-weight="bold">fusível 10 A</text>')
A(f'<text x="376" y="{by+248}" text-anchor="end" font-size="11" fill="#55606e">cabo 2 x 2,5 mm²</text>')
A(f'<text x="478" y="{by+150}" font-size="11">13,8 V</text>')
# optional UV-5R battery eliminator
dc(f"M330 {py} V{py-30} H150 V{by+90}", "#e07b00")
A(f'<text x="160" y="{py-48}" font-size="11" fill="#b06000">opcional: eliminador de bateria do UV-5R (12 V)</text>')
A(f'<text x="160" y="{py-14}" font-size="11" fill="#b06000">ou use a própria bateria do rádio</text>')
A(f'<rect x="138" y="{by+150}" width="24" height="12" rx="5" fill="#fff" stroke="#e07b00" stroke-width="2"/>')
A(f'<text x="172" y="{by+160}" font-size="11" fill="#b06000">fusível 2 A</text>')

# ground bus
gy = 900
A(f'<path d="M100 {gy} H1388" stroke="#2f7d4f" stroke-width="6"/>')
A(f'<text x="110" y="{gy+24}" font-size="13" font-weight="bold" fill="#2f7d4f">barramento de terra (barra de cobre ou cabo grosso)</text>')
for x, top in ((430, py + 100), (532, by + 90), (725, by + 90), (1245, by + 340)):
    A(f'<path d="M{x} {top} V{gy}" stroke="#2f7d4f" stroke-width="3" stroke-dasharray="7 4"/>')
A(f'<path d="M{mx+8} 345 H1388 V{gy}" stroke="#2f7d4f" stroke-width="3" stroke-dasharray="7 4" fill="none"/>')
A(f'<text x="1382" y="{gy-20}" text-anchor="end" font-size="11" fill="#2f7d4f">terra do mastro</text>')
# ground rod
A(f'<path d="M1200 {gy} V{gy+50}" stroke="#2f7d4f" stroke-width="5"/>')
A(f'<path d="M1180 {gy+50} H1220 M1188 {gy+58} H1212 M1196 {gy+66} H1204" stroke="#2f7d4f" stroke-width="3"/>')
A(f'<text x="1170" y="{gy+60}" text-anchor="end" font-size="12" font-weight="bold" fill="#2f7d4f">haste de terra (cobreada, 1,5-2,4 m)</text>')

notes(o, 40, 990, W - 80, 75, [
    ("", "Ordem dos testes: 1) UV-5R sozinho -> medidor de ROE -> antena: ajuste até ROE abaixo de 1,5.  2) acrescente o filtro: ROE ainda abaixo de 1,5.  3) acrescente o Mirage: ~15-20 W em LOW."),
    ("", "Nunca transmita com o Mirage sem antena (ou carga fantasma de 50 ohms).  Desconecte o coaxial principal da estação em dias de tempestade."),
], lh=22)
A('</svg>')
open(sys.argv[2], "w", encoding="utf-8").write("\n".join(o) + "\n")
