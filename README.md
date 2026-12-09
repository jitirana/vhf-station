# Estação VHF (2 m) e UHF (70 cm)

Uma estação FM simples de 2 m (144-148 MHz), montada com peças que já existiam:
Baofeng UV-5R, amplificador Mirage B23A (30 W), fonte S-360-12,
um filtro passa-baixa caseiro e uma antena ground plane de 1/4 de onda caseira.

## Ligações da estação

![Ligações da estação](docs/station-vhf.png)

Caminho do RF: UV-5R (LOW, 1 W) -> jumper SMA macho / PL-259 -> ENTRADA do Mirage -> SAÍDA do Mirage
-> filtro passa-baixa de 2 m -> medidor de ROE/potência -> coaxial principal -> protetor de surto -> antena.

- Mirage B23A em 13,8 V da S-360-12 (ajuste o V.ADJ sem carga), fusível de 10 A, cabo 2 x 2,5 mm².
- Chave de modo em FM. UV-5R sempre em LOW com o Mirage na linha (~15-20 W na saída).
- Terra comum: fonte, Mirage, filtro, protetor de surto e mastro ligados a uma haste de terra.
- Nunca transmita com o Mirage sem antena ou sem carga fantasma de 50 ohms.

## Antena ground plane de 2 m

![Antena ground plane](docs/antenna-2m.png)

Irradiante de 49 cm (corte em 51 cm e vá aparando), 4 radiais de 52 cm inclinados 45° para baixo,
num SO-239 de painel. Meta: ROE abaixo de 1,5 em 144-148 MHz.

Ligação do cabo: o vivo do coaxial vai ao pino central (irradiante) e a malha ao corpo do conector,
à flange e aos radiais. Com PL-259 no cabo, basta rosquear no SO-239 da antena.

## Filtro passa-baixa de 2 m

![Filtro passa-baixa](docs/lpf-2m.png)

Chebyshev de 7 polos (ripple 0,1 dB), corte em ~160 MHz, 50 ohms, até 50 W.
C1 = C7 = 22 pF, C3 = C5 = 39 pF (ou 22 + 18 pF em paralelo), todos NP0/C0G de 500 V ou mais,
L2 = L6 = 4 espiras (8 mm de comprimento), L4 = 4 espiras (6,5 mm), fio de 1 mm numa forma de 6 mm.
O UV-5R gera harmônicos; com 30 W o filtro é recomendado.

## Ordem dos testes

1. UV-5R sozinho -> medidor de ROE -> antena: ajuste a antena até ROE abaixo de 1,5.
2. Acrescente o filtro passa-baixa: a ROE deve continuar abaixo de 1,5.
3. Acrescente o Mirage: ~15-20 W com o UV-5R em LOW.

## Estação UHF (70 cm)

Primeiro objetivo: falar via repetidora em **439,650 MHz** com o próprio Baofeng UV-5R
(o canal da repetidora já está programado no rádio).

![Ligações da estação UHF](docs/station-uhf.png)

Caminho do RF: UV-5R -> jumper SMA macho / PL-259 (curto) -> medidor de ROE (430-440 MHz)
-> coaxial principal -> protetor de surto -> antena de 70 cm.

- **Separado da estação de 2 m:** o Mirage B23A só amplifica 2 m, e o filtro passa-baixa de 2 m
  (corte em 160 MHz) bloqueia 440 MHz e devolve a potência ao rádio. Nenhum dos dois entra aqui.
- UV-5R em LOW (~1 W) sempre que a repetidora abrir bem; HIGH (~4 W) só se precisar.
- Confira se o medidor de ROE cobre 430-440 MHz; muitos medidores baratos são só HF/VHF.
- Em UHF o coaxial perde muito mais que em 2 m: RG-8X até ~8 m, RG-213 ou LMR-400 se maior.
  Evite RG-58 (perde ~3,5 dB a cada 10 m em 440 MHz).

### Antenas, em ordem de melhoria

1. **Antena de borracha original:** curta e ineficiente; serve só se a repetidora estiver perto.
2. **Antena de mão maior (tipo Nagoya NA-771, SMA fêmea no UV-5R):** ganha alguns dB no rádio
   na mão. Há muitas falsificadas; compre de vendedor confiável.
3. **Antena externa (recomendada em casa):** ground plane de 1/4 de onda no alto, com visada para a
   repetidora. Altura e cabo curto valem mais que qualquer antena de mão.

### Antena ground plane de 70 cm

![Antena ground plane de 70 cm](docs/antenna-70cm.png)

A mesma construção da antena de 2 m, três vezes menor: irradiante de 16,2 cm (corte em 17,7 cm e
vá aparando de 2 em 2 mm), 4 radiais de 17,6 cm inclinados 45° para baixo, num SO-239 de painel.
Ajuste na frequência em que o rádio **transmite** (a entrada da repetidora). Meta: ROE abaixo de 1,5.

### Yagi de 5 elementos para a PT7ON (Orós)

A repetidora PT7ON fica em Orós-CE, a ~43 km de Cedro na direção NNE. Nessa distância o que decide
é a visada e o ganho da antena, não a potência. A Yagi não aumenta a potência do rádio: ela concentra
a potência numa direção só. Na direção de Orós, isso dá ~8 dB a mais que a plano terra, tanto para
transmitir quanto para receber (4 W numa Yagi equivalem a ~25 W numa plano terra).

![Yagi de 5 elementos para 70 cm](docs/yagi-70cm.png)

| Elemento | Comprimento | Posição na gôndola |
|---|---|---|
| Refletor | 337 mm | 0 |
| Excitado (duas metades de 157 mm, vão de 10 mm) | 324 mm | 89 mm |
| D1 | 300 mm | 163 mm |
| D2 | 305 mm | 332 mm |
| D3 | 294 mm | 486 mm |

- Vareta de 3 mm, gôndola de PVC ou madeira (sem metal), elementos na **vertical**.
- Coaxial ligado direto no excitado (vivo na metade de cima, malha na de baixo), com 3-4 ferrites de
  encaixe junto ao ponto de alimentação.
- Modelo NEC-2 (`tools/yagi70_nec.py`, precisa de `pip install PyNEC`): ~10,5 dBi, frente/costas
  ~20 dB, ROE abaixo de 1,4 de 433 a 446 MHz. Com o mastro 25 cm atrás do refletor, quase nada muda.

### Fixação da Yagi em PVC

![Fixação da Yagi em PVC](docs/yagi-mount.png)

Tudo em PVC, sem metal na gôndola (~R$ 75, fora as varetas e o coaxial):

- **Gôndola:** eletroduto de PVC rígido 3/4", ~80 cm. Cada elemento atravessa a gôndola por furos de 3 mm
  bem no centro, é travado com 2 abraçadeiras de nylon pretas em X, e os furos são vedados com silicone.
- **Excitado:** num condulete 3/4" tipo C, que emenda as duas partes da gôndola. As duas metades entram em
  2 bornes cortados de uma barra de conectores (sindal), com 10 mm de vão; o vivo vai no borne de cima e a
  malha no de baixo. Cada metade mede 157 mm da ponta até o vão.
- **Mastro:** um condulete 3/4" tipo T, 250 mm atrás do refletor. Um toco de eletroduto entra ~10 cm no
  mastro e é apertado com uma abraçadeira rosca sem fim sobre 2 cortes de serra. Afrouxe para girar no
  ajuste fino; depois aperte e marque a posição.

### Como apontar e usar

![Como apontar a Yagi](docs/yagi-aiming.png)

1. Aponte a frente da Yagi (os diretores) para **~22° verdadeiros**, que são **~44° na bússola**
   (declinação magnética de ~21,5° oeste em Cedro; confira num app). O azimute foi calculado até o
   centro de Orós; a repetidora pode estar alguns graus ao lado.
2. Faça o ajuste fino pelo ouvido: com alguém falando pela repetidora, gire 5° por vez e fique onde o
   sinal estiver mais limpo. O feixe tem ~±30°, então um erro de 10° quase não muda nada.
3. Escute antes de transmitir, comece em LOW e passe para HIGH só se a repetidora não abrir.
   Identifique-se no início e no fim do contato e faça câmbios curtos.
4. A Yagi só cobre Orós: para outras repetidoras, use a plano terra.

## Desenhos

Os arquivos SVG e PNG em `docs/` são gerados pelos scripts em `tools/`:

```
python3 tools/lpf2m.py docs/lpf-2m.svg
python3 tools/vhf.py docs/antenna-2m.svg docs/station-vhf.svg
python3 tools/uhf.py docs/antenna-70cm.svg docs/station-uhf.svg
python3 tools/yagi70.py docs/yagi-70cm.svg docs/yagi-aiming.svg
python3 tools/yagi_mount.py docs/yagi-mount.svg
```

Operar em 2 m e 70 cm exige licença de radioamador.
