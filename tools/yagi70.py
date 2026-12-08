#!/usr/bin/env python3
# Two drawings for the 70 cm station: a 5-element Yagi for 439.650 MHz (vertical polarisation)
# and how to aim it from Cedro-CE at the PT7ON repeater in Orós-CE.
# Dimensions come from tools/yagi70_nec.py (NEC-2 model, 3 mm rod, non-metallic boom).
import math
import sys

# (name, length mm, position on the boom from the reflector, mm)
ELEMENTS = [("Refletor", 337, 0), ("Excitado", 324, 89), ("D1", 300, 163), ("D2", 305, 332), ("D3", 294, 486)]
GAP = 10                       # gap at the centre of the driven element, mm
STATION = (-6.60, -39.06)      # Cedro-CE (same as radio-shams)
TARGET = (-6.2433, -38.9136)   # Orós-CE, town centre (exact repeater site unknown)
DECLINATION = -21.5            # magnetic declination, degrees (west negative); check before use


def bearing_distance(a, b):
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dl = math.radians(b[1] - a[1])
    y = math.sin(dl) * math.cos(p2)
    x = math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl)
    brg = math.degrees(math.atan2(y, x)) % 360
    d = 6371 * math.acos(math.sin(p1) * math.sin(p2) + math.cos(p1) * math.cos(p2) * math.cos(dl))
    return brg, d


def svg(W, H, title):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            'font-family="Arial, Helvetica, sans-serif" font-size="14">',
            f'<title>{title}</title>', f'<rect width="{W}" height="{H}" fill="#ffffff"/>']


def notes(o, x, y, w, h, items, lh=22):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fafbfc" stroke="#c9ced6" stroke-width="1.5"/>')
    yy = y + 28
    for k, t in items:
        fw = ' font-weight="bold"' if k == "b" else ''
        o.append(f'<text x="{x+20}" y="{yy}" font-size="13"{fw}>{t}</text>')
        yy += lh


# ===================== Yagi =====================
W, H = 1400, 1120
o = svg(W, H, "Yagi de 5 elementos para 70 cm")
A = o.append
A(f'<text x="{W/2}" y="40" text-anchor="middle" font-size="21" font-weight="bold">Yagi de 5 elementos para 439,650 MHz - polarização VERTICAL (vista de lado)</text>')
A(f'<text x="{W/2}" y="64" text-anchor="middle" font-size="13" fill="#55606e">Ganho ~10 dBi (~8 dB acima da plano terra), frente/costas ~20 dB, ROE abaixo de 1,4 de 433 a 446 MHz (modelo NEC-2).  Gôndola de PVC ou madeira, elementos de vareta de 3 mm.</text>')

S = 1.1
bx0, by = 360, 420                  # reflector x, boom centre line
behind = 250                        # boom extension behind the reflector, mm
mx = bx0 - (behind - 20) * S        # mast
# boom
A(f'<rect x="{bx0-behind*S}" y="{by-10}" width="{(486+behind+40)*S}" height="20" rx="4" fill="#e8dcc4" stroke="#a08a5c" stroke-width="1.5"/>')
A(f'<text x="{mx+30}" y="{by-38}" font-size="12" fill="#7a6640">gôndola: PVC 20-25 mm</text>')
A(f'<text x="{mx+30}" y="{by-22}" font-size="12" fill="#7a6640">ou madeira, sem metal</text>')
# mast
mx = bx0 - (behind - 20) * S
A(f'<rect x="{mx-14}" y="{by+10}" width="28" height="380" fill="#c4c9cf" stroke="#8a8f96"/>')
A(f'<text x="{mx+22}" y="{by+360}" text-anchor="start" font-size="13" fill="#55606e">mastro</text>')
A(f'<path d="M{mx-24} {by-16} H{mx+24} M{mx-24} {by+16} H{mx+24}" stroke="#55606e" stroke-width="4"/>')
A(f'<text x="{mx}" y="{by-170}" text-anchor="middle" font-size="12">mastro termina</text>')
A(f'<text x="{mx}" y="{by-155}" text-anchor="middle" font-size="12">na gôndola,</text>')
A(f'<text x="{mx}" y="{by-140}" text-anchor="middle" font-size="12">25 cm ATRÁS</text>')
A(f'<text x="{mx}" y="{by-125}" text-anchor="middle" font-size="12">do refletor</text>')
A(f'<path d="M{mx} {by-118} V{by-24}" stroke="#55606e" stroke-width="1" stroke-dasharray="4 3"/>')
# direction arrow
A(f'<path d="M{bx0+486*S+20} {by} H{bx0+486*S+70}" stroke="#d62728" stroke-width="4"/>')
A(f'<path d="M{bx0+486*S+70} {by-12} L{bx0+486*S+90} {by} L{bx0+486*S+70} {by+12} Z" fill="#d62728"/>')
A(f'<text x="{bx0+486*S+55}" y="{by-22}" text-anchor="middle" font-size="14" font-weight="bold" fill="#d62728">para Orós</text>')
# elements
for name, l, x in ELEMENTS:
    ex = bx0 + x * S
    top, bot = by - l / 2 * S, by + l / 2 * S
    col = "#b08d2a" if name != "Excitado" else "#1f5fa8"
    if name == "Excitado":
        A(f'<path d="M{ex} {top} V{by-GAP/2*S}" stroke="{col}" stroke-width="6" stroke-linecap="round"/>')
        A(f'<path d="M{ex} {by+GAP/2*S} V{bot}" stroke="{col}" stroke-width="6" stroke-linecap="round"/>')
    else:
        A(f'<path d="M{ex} {top} V{bot}" stroke="{col}" stroke-width="6" stroke-linecap="round"/>')
    A(f'<text x="{ex}" y="{top-28}" text-anchor="middle" font-size="14" font-weight="bold" fill="{col}">{name}</text>')
    A(f'<text x="{ex}" y="{top-10}" text-anchor="middle" font-size="14" font-weight="bold">{l} mm</text>')
    # position dimension
    A(f'<path d="M{ex} {bot+12} V{bot+42 + (0 if name != "Excitado" else 0)}" stroke="#1f5fa8" stroke-width="1"/>')
# positions line
py = by + 337 / 2 * S + 60
A(f'<path d="M{bx0} {py} H{bx0+486*S}" stroke="#1f5fa8" stroke-width="1.5"/>')
for name, l, x in ELEMENTS:
    ex = bx0 + x * S
    A(f'<path d="M{ex} {py-8} V{py+8}" stroke="#1f5fa8" stroke-width="2"/>')
    A(f'<text x="{ex}" y="{py+26}" text-anchor="middle" font-size="13" font-weight="bold" fill="#1f5fa8">{x}</text>')
A(f'<text x="{bx0+486*S/2}" y="{py+48}" text-anchor="middle" font-size="12" fill="#1f5fa8">posição de cada elemento na gôndola, em mm, medida a partir do refletor (centro a centro)</text>')
# 25 cm dimension behind
A(f'<path d="M{mx} {py} H{bx0}" stroke="#55606e" stroke-width="1" stroke-dasharray="4 3"/>')
A(f'<text x="{(mx+bx0)/2}" y="{py-8}" text-anchor="middle" font-size="12" fill="#55606e">250</text>')

# feed detail
fx, fy = 1185, 380
A(f'<rect x="{fx-195}" y="{fy-250}" width="385" height="480" rx="8" fill="#eef7ee" stroke="#9cc5a6" stroke-width="1.5"/>')
A(f'<text x="{fx}" y="{fy-222}" text-anchor="middle" font-size="15" font-weight="bold">Detalhe: ligação do excitado</text>')
A(f'<rect x="{fx-60}" y="{fy-40}" width="120" height="80" rx="6" fill="#ffffff" stroke="#55606e" stroke-width="1.5"/>')
A(f'<text x="{fx+66}" y="{fy-28}" font-size="11" fill="#55606e">caixinha de</text>')
A(f'<text x="{fx+66}" y="{fy-14}" font-size="11" fill="#55606e">passagem (vedada)</text>')
A(f'<path d="M{fx} {fy-200} V{fy-8}" stroke="#1f5fa8" stroke-width="6" stroke-linecap="round"/>')
A(f'<path d="M{fx} {fy+8} V{fy+150}" stroke="#1f5fa8" stroke-width="6" stroke-linecap="round"/>')
A(f'<text x="{fx+14}" y="{fy-120}" font-size="12" font-weight="bold" fill="#1f5fa8">metade de cima: 157 mm</text>')
A(f'<text x="{fx+14}" y="{fy+110}" font-size="12" font-weight="bold" fill="#1f5fa8">metade de baixo: 157 mm</text>')
A(f'<text x="{fx-66}" y="{fy+4}" text-anchor="end" font-size="12" fill="#d62728" font-weight="bold">vão de 10 mm</text>')
A(f'<path d="M{fx} {fy-8} C{fx-30} {fy-8} {fx-40} {fy+10} {fx-40} {fy+20}" stroke="#b08d2a" stroke-width="3" fill="none"/>')
A(f'<path d="M{fx} {fy+8} C{fx+30} {fy+8} {fx+20} {fy+20} {fx+10} {fy+28}" stroke="#9aa0a6" stroke-width="3" fill="none"/>')
A(f'<text x="{fx-185}" y="{fy-60}" font-size="12" fill="#8a6d1a" font-weight="bold">vivo -> metade de CIMA</text>')
A(f'<text x="{fx-185}" y="{fy-44}" font-size="12" fill="#55606e" font-weight="bold">malha -> metade de BAIXO</text>')
A(f'<path d="M{fx-20} {fy+40} C{fx-80} {fy+80} {fx-110} {fy+110} {fx-120} {fy+150}" stroke="#222" stroke-width="6" fill="none"/>')
for i in range(3):
    yy = fy + 70 + i * 30
    xx = fx - 50 - i * 22
    A(f'<rect x="{xx-14}" y="{yy-12}" width="28" height="24" rx="4" fill="#555" transform="rotate(-35 {xx} {yy})"/>')
A(f'<text x="{fx-185}" y="{fy+180}" font-size="12">3-4 ferrites de encaixe no coaxial, junto à caixinha</text>')
A(f'<text x="{fx-185}" y="{fy+196}" font-size="12">(choke contra corrente na malha).</text>')
A(f'<text x="{fx-185}" y="{fy+216}" font-size="12">Pontas do coaxial: no máximo 1 cm sem malha.</text>')

notes(o, 40, 845, W - 80, 260, [
    ("b", "Material (~R$ 40-80)"),
    ("", "Vareta de alumínio, latão ou cobre de 3 mm (2,5-4 mm também serve; com 4 mm encurte tudo 2 mm).  Gôndola de PVC ou madeira.  Caixinha de passagem pequena, 2 parafusos M3 com terminal olhal."),
    ("", "Elementos passados por furos na gôndola, centralizados (metade para cima, metade para baixo), presos com cola epóxi ou abraçadeira.  Coaxial RG-213 / LMR-400 (ou RG-8X se curto) com PL-259 ou N."),
    ("b", "Montagem"),
    ("", "Elementos na VERTICAL (a repetidora usa polarização vertical: com a Yagi deitada você perderia 20 dB ou mais).  Corte com precisão de 1 mm e meça centro a centro."),
    ("", "Nenhum metal na gôndola nem paralelo aos elementos na frente da antena.  Coaxial sai pela gôndola para trás e desce pelo mastro, nunca na frente dos diretores."),
    ("b", "Ajuste"),
    ("", "Normalmente não precisa: o modelo dá ROE abaixo de 1,4 em toda a faixa de 433-446.  Se a ROE passar de 1,5, ajuste só o excitado: ROE menor abaixo da frequência = excitado comprido, encurte 1 mm em cada ponta."),
    ("", "Meça com a antena já no mastro, apontada para Orós, longe de telhado e de outros metais (ao menos 1 m)."),
], lh=25)
A('</svg>')
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(o) + "\n")


# ===================== aiming =====================
brg, dist = bearing_distance(STATION, TARGET)
mag = (brg - DECLINATION) % 360
W, H = 1400, 940
o = svg(W, H, "Como apontar a Yagi para Orós")
A = o.append
A(f'<text x="{W/2}" y="40" text-anchor="middle" font-size="21" font-weight="bold">Como apontar a Yagi: Cedro-CE -> repetidora PT7ON em Orós-CE</text>')
A(f'<text x="{W/2}" y="64" text-anchor="middle" font-size="13" fill="#55606e">Distância ~{dist:.0f} km.  Azimute verdadeiro ~{brg:.0f}°.  Na bússola (declinação ~{-DECLINATION:.1f}° oeste): ~{mag:.0f}°.  Calculado até o centro de Orós; a repetidora pode estar alguns graus ao lado.</text>')
cx, cy, r = 360, 470, 280
A(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f4f7fa" stroke="#55606e" stroke-width="2"/>')
for d in range(0, 360, 10):
    a = math.radians(d)
    l = 18 if d % 30 == 0 else 8
    A(f'<path d="M{cx+r*math.sin(a)} {cy-r*math.cos(a)} L{cx+(r-l)*math.sin(a)} {cy-(r-l)*math.cos(a)}" stroke="#55606e" stroke-width="2"/>')
for d, t in ((0, "N"), (90, "L"), (180, "S"), (270, "O")):
    a = math.radians(d)
    A(f'<text x="{cx+(r+24)*math.sin(a)}" y="{cy-(r+24)*math.cos(a)+6}" text-anchor="middle" font-size="18" font-weight="bold">{t}</text>')


def ray(deg, col, label, sub, w=5, dash=""):
    a = math.radians(deg)
    x2, y2 = cx + (r - 75) * math.sin(a), cy - (r - 75) * math.cos(a)
    da = f' stroke-dasharray="{dash}"' if dash else ''
    A(f'<path d="M{cx} {cy} L{x2} {y2}" stroke="{col}" stroke-width="{w}"{da}/>')
    A(f'<text x="{x2+12}" y="{y2-6}" font-size="15" font-weight="bold" fill="{col}">{label}</text>')
    A(f'<text x="{x2+12}" y="{y2+12}" font-size="12" fill="{col}">{sub}</text>')


ray(0, "#55606e", "", "", 2, "6 4")
ray(DECLINATION, "#6d3fc0", "N magnético", f"(~{-DECLINATION:.1f}° a oeste)", 2, "6 4")
ray(brg, "#d62728", f"Orós {brg:.0f}° verdadeiro", f"= {mag:.0f}° na bússola", 6)
A(f'<circle cx="{cx}" cy="{cy}" r="8" fill="#1f5fa8"/>')
A(f'<text x="{cx-12}" y="{cy+28}" text-anchor="end" font-size="14" font-weight="bold" fill="#1f5fa8">Cedro (você)</text>')
a = math.radians(brg)
A(f'<path d="M{cx+120*math.sin(a)} {cy-120*math.cos(a)} A120 120 0 0 0 {cx} {cy-120}" stroke="#d62728" stroke-width="1.5" fill="none"/>')
A(f'<text x="{cx+16}" y="{cy-128}" font-size="13" fill="#d62728">{brg:.0f}°</text>')

notes(o, 720, 100, 640, 770, [
    ("b", "1. Apontar (antes de transmitir)"),
    ("", f"Bússola ou celular: aponte a FRENTE da Yagi (diretores) para {mag:.0f}° magnéticos,"),
    ("", f"ou {brg:.0f}° se o app mostrar norte verdadeiro.  Afaste a bússola de metal."),
    ("", "Outra forma: no Google Earth, trace a linha Cedro -> Orós e escolha"),
    ("", "um ponto de referência no horizonte (morro, torre, árvore) nessa direção."),
    ("", "Elementos na VERTICAL.  Gôndola na horizontal (ou levemente para cima)."),
    ("b", "2. Ajuste fino pelo ouvido"),
    ("", "Peça a um colega que fale pela repetidora (ou espere o QSO de alguém)."),
    ("", "Gire a antena aos poucos, 5° por vez, para um lado e para o outro."),
    ("", "Fique onde o chiado some e o sinal está mais limpo.  Marque no mastro."),
    ("", "O feixe tem ~±30° de largura: um erro de 10° quase não muda nada."),
    ("b", "3. Primeiro QSO"),
    ("", "Rádio no canal da repetidora (o deslocamento já está programado)."),
    ("", "Escute antes: só transmita com a frequência livre."),
    ("", "Comece em LOW (1 W).  Com a Yagi isso já equivale a ~8 W da plano terra."),
    ("", "Se a repetidora não abrir ou o colega reportar chiado, passe para HIGH."),
    ("", "Chamada: 'PT7ON, aqui [seu indicativo], na escuta?'  Identifique-se no"),
    ("", "início e no fim do contato.  Câmbios curtos: a repetidora tem tempo limite."),
    ("b", "4. Cuidados"),
    ("", "Nunca transmita com a antena desligada ou com ROE acima de 2."),
    ("", "UV-5R em HIGH aquece: câmbios curtos.  Use o eliminador de bateria em casa."),
    ("", "Aterre o mastro e use o protetor de surto (mesmo terra da estação de 2 m)."),
    ("", "Desconecte o coaxial em dias de tempestade."),
    ("", "A Yagi só cobre Orós: para outras repetidoras, use a plano terra."),
    ("b", "Por que vale a pena"),
    ("", f"A {dist:.0f} km, potência não é o problema; o ganho e a altura são.  A Yagi"),
    ("", "dá ~8 dB a mais que a plano terra para TRANSMITIR e para RECEBER,"),
    ("", "e rejeita ruído e interferência que vêm de outras direções."),
], lh=26)
A('</svg>')
open(sys.argv[2], "w", encoding="utf-8").write("\n".join(o) + "\n")
