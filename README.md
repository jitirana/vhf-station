# Estação VHF (2 m)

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

## Desenhos

Os arquivos SVG e PNG em `docs/` são gerados pelos scripts em `tools/`:

```
python3 tools/lpf2m.py docs/lpf-2m.svg
python3 tools/vhf.py docs/antenna-2m.svg docs/station-vhf.svg
```

Operar em 2 m exige licença de radioamador.
