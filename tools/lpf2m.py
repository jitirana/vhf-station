#!/usr/bin/env python3
# 2 m low-pass filter drawing: 7-pole Chebyshev 0.1 dB, fc ~160 MHz, 50 ohm.
import sys
W, H = 1400, 1100
o = []
A = o.append
A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
  'font-family="Arial, Helvetica, sans-serif" font-size="14">')
A('<title>Filtro passa-baixa de 2 m</title>')
A(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
A(f'<text x="{W/2}" y="40" text-anchor="middle" font-size="21" font-weight="bold">Filtro passa-baixa de 2 m (144-148 MHz) - Chebyshev de 7 polos, 50 ohms, até 50 W</text>')
A(f'<text x="{W/2}" y="64" text-anchor="middle" font-size="13" fill="#55606e">Vai entre a saída do Mirage B23A e a antena (ou o medidor de ROE). Corte em ~160 MHz; 2º harmônico (290 MHz) ~50 dB mais fraco.</text>')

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
so239(xs["IN"], "ENTRADA (do Mirage)", True)
so239(xs["OUT"], "SAÍDA (antena)", False)
A(f'<path d="M{xs["IN"]+18} {Y} H{xs["C1"]} M{xs["C7"]} {Y} H{xs["OUT"]-18}" stroke="#222" stroke-width="2.5"/>')
coil(xs["C1"], xs["C3"], Y, "L2", "70 nH - 4 espiras")
coil(xs["C3"], xs["C5"], Y, "L4", "78 nH - 4 espiras (mais juntas)")
coil(xs["C5"], xs["C7"], Y, "L6", "70 nH - 4 espiras")
cap(xs["C1"], "C1", "22 pF", "NP0, 500 V+")
cap(xs["C3"], "C3", "39 pF", "NP0 (ou 22 + 18 pF)")
cap(xs["C5"], "C5", "39 pF", "NP0 (ou 22 + 18 pF)")
cap(xs["C7"], "C7", "22 pF", "NP0, 500 V+")
A(f'<path d="M{xs["IN"]} {G} H{xs["OUT"]}" stroke="#222" stroke-width="3"/>')
A(f'<text x="{W/2}" y="{G+22}" text-anchor="middle" font-size="12" fill="#55606e">terra = placa cobreada / caixa metálica, ligada ao corpo dos dois SO-239</text>')

# ---------- coil detail ----------
bx, by = 40, 370
A(f'<rect x="{bx}" y="{by}" width="470" height="350" rx="8" fill="#fbf7ef" stroke="#d8c7a3" stroke-width="1.5"/>')
A(f'<text x="{bx+20}" y="{by+28}" font-size="16" font-weight="bold">Como enrolar L2, L4, L6 (núcleo de ar)</text>')
# drill bit
A(f'<rect x="{bx+60}" y="{by+95}" width="330" height="36" fill="#c4c9cf" stroke="#8a8f96"/>')
A(f'<text x="{bx+225}" y="{by+232}" text-anchor="middle" font-size="12" fill="#55606e">broca de 6 mm (forma, retirada depois)</text>')
cx0 = bx + 170
for i in range(4):
    x = cx0 + i * 26
    A(f'<ellipse cx="{x}" cy="{by+113}" rx="8" ry="27" fill="none" stroke="#b8730a" stroke-width="5"/>')
A(f'<path d="M{cx0-8} {by+113} H{cx0-70} V{by+190}" stroke="#b8730a" stroke-width="5" fill="none"/>')
A(f'<path d="M{cx0+3*26+8} {by+113} H{cx0+3*26+70} V{by+190}" stroke="#b8730a" stroke-width="5" fill="none"/>')
A(f'<text x="{cx0-75}" y="{by+208}" text-anchor="middle" font-size="12">perna 5 mm</text>')
A(f'<text x="{cx0+3*26+75}" y="{by+208}" text-anchor="middle" font-size="12">perna 5 mm</text>')
A(f'<path d="M{cx0-8} {by+70} H{cx0+3*26+8}" stroke="#1f5fa8" stroke-width="1.5"/>')
A(f'<path d="M{cx0-8} {by+64} V{by+76} M{cx0+3*26+8} {by+64} V{by+76}" stroke="#1f5fa8" stroke-width="1.5"/>')
A(f'<text x="{cx0+39}" y="{by+60}" text-anchor="middle" font-size="12" fill="#1f5fa8" font-weight="bold">comprimento: L2/L6 8 mm, L4 6,5 mm</text>')
lines = [
    "Fio: cobre nu ou esmaltado de 1,0-1,3 mm (ou o miolo de",
    "cabo de 1,5 mm² sem a capa).",
    "4 espiras numa broca de 6 mm (diâmetro interno 6 mm).",
    "Abra as espiras até o comprimento acima; menor = mais nH.",
    "Raspe o esmalte das pontas antes de soldar.",
]
for i, t in enumerate(lines):
    A(f'<text x="{bx+20}" y="{by+258+i*18}" font-size="12.5">{t}</text>')

# ---------- layout ----------
lx, ly = 540, 370
A(f'<rect x="{lx}" y="{ly}" width="820" height="350" rx="8" fill="#f4f7fa" stroke="#c9ced6" stroke-width="1.5"/>')
A(f'<text x="{lx+20}" y="{ly+28}" font-size="16" font-weight="bold">Montagem: vista de cima numa placa cobreada (plano de terra)</text>')
px0, py0, pw, ph = lx + 70, ly + 70, 680, 190
A(f'<rect x="{px0}" y="{py0}" width="{pw}" height="{ph}" rx="4" fill="#d9a066" stroke="#8a5a12" stroke-width="2"/>')
A(f'<text x="{px0+pw/2}" y="{py0+ph-12}" text-anchor="middle" font-size="12" fill="#5a3a0a">cobre para cima = GND (~12 x 4 cm)</text>')
# end walls with SO-239
for x, t in ((px0 - 22, "ENTRADA"), (px0 + pw, "SAÍDA")):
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
A(f'<text x="{px0+pw/2}" y="{py0+18}" text-anchor="middle" font-size="11.5" fill="#5a3a0a">pontos cinza = emendas no ar, presas pelas pernas (não precisa furar)</text>')
lt = [
    "Capacitores em pé: uma perna soldada direto no cobre (ponto escuro), a outra na emenda das bobinas.",
    "Pernas o mais curtas possível (3-5 mm). C3 e C5: 39 pF (ou 22 + 18 pF lado a lado, em paralelo).",
    "Bobinas em linha, ~1 cm entre elas. Uma caixa fechada (metal ou placa cobreada) é melhor (sem vazar RF).",
]
for i, t in enumerate(lt):
    A(f'<text x="{lx+20}" y="{ly+282+i*17}" font-size="12">{t}</text>')

# ---------- notes ----------
ny = 750
A(f'<rect x="40" y="{ny}" width="{W-80}" height="330" rx="8" fill="#fafbfc" stroke="#c9ced6" stroke-width="1.5"/>')
notes = [
    ("b", "Componentes"),
    ("", "2 x 22 pF (C1, C7) e 2 x 39 pF (C3, C5), cerâmicos NP0 (C0G), 500 V ou mais.  Alternativa para C3/C5: 22 + 18 pF em paralelo.  NÃO use Y5V/Z5U."),
    ("", "Capacitores de mica prateada ou de 'porcelana' para RF também servem.  ~50 cm de fio de cobre de 1 mm.  2 x SO-239 de painel.  Placa cobreada ou caixa metálica."),
    ("b", "Desempenho esperado"),
    ("", "Faixa 144-148 MHz: perda abaixo de 0,3 dB, ROE abaixo de 1,4.  2º harmônico 290 MHz: ~ -50 dB.  3º harmônico 435 MHz: -60 dB ou melhor (depende da montagem)."),
    ("b", "Teste antes de transmitir pelo filtro"),
    ("", "1. Com NanoVNA (o melhor): S21 plano até ~155 MHz, S11 abaixo de -15 dB em 145 MHz.  Abra ou aperte as bobinas para ajustar."),
    ("", "2. Sem VNA: UV-5R em LOW -> medidor de ROE/potência -> filtro -> carga fantasma de 50 ohms (ou boa antena).  ROE abaixo de 1,5 em 145 MHz."),
    ("", "   Se a ROE ficar alta: aperte um pouco a L4, ou abra a L2/L6, e meça de novo.  Depois, 30 s com o Mirage: capacitores e bobinas só mornos."),
    ("b", "Estação"),
    ("", "UV-5R (LOW, 1 W) -> Mirage B23A (chave SSB/FM em FM) -> este filtro -> medidor de ROE -> antena.  Mirage em 13,8 V da S-360-12 (fusível 10 A)."),
    ("", "Valores calculados: Chebyshev ripple 0,1 dB, n = 7, fc 160 MHz: C1 = C7 = 23,5 pF, C3 = C5 = 41,7 pF, L2 = L6 = 70,8 nH, L4 = 78,3 nH."),
]
y = ny + 28
for k, t in notes:
    fw = ' font-weight="bold"' if k == "b" else ''
    A(f'<text x="60" y="{y}" font-size="13"{fw}>{t}</text>')
    y += 25
A('</svg>')
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(o) + "\n")
