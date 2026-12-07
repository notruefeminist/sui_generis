# antigravity vs Claude su tutto il dataset (n = 569)

## Totale (n = 569)

| etichetta | accordo grezzo | κ |
|---|---|---|
| stance | 58% | 0.45 |
| focus | 78% | 0.61 |
| insulto_verso | 86% | 0.43 |

## YouTube (n = 497)

| etichetta | accordo grezzo | κ |
|---|---|---|
| stance | 61% | 0.48 |
| focus | 77% | 0.58 |
| insulto_verso | 85% | 0.44 |

## Instagram (n = 72)

| etichetta | accordo grezzo | κ |
|---|---|---|
| stance | 40% | 0.26 |
| focus | 82% | 0.67 |
| insulto_verso | 90% | 0.28 |

## Distribuzione della stance

| stance | Claude | antigravity |
|---|---|---|
| pro_yasmina | 303 | 151 |
| pro_esmeralda | 128 | 86 |
| neutro_o_entrambe | 16 | 20 |
| tema_senza_schierarsi | 58 | 157 |
| off_topic | 64 | 155 |

Quando entrambi prendono posizione (n = 229): stessa direzione in 223.
Rapporto pro Yasmina / pro Esmeralda: Claude 303/128 = 2.4 · antigravity 151/86 = 1.8

## Insulti per bersaglio (tutto il dataset)

| bersaglio | Claude | antigravity |
|---|---|---|
| esmeralda | 13 | 26 |
| yasmina | 7 | 12 |
| entrambe | 1 | 1 |
| femminismo/femministe | 3 | 19 |
| altri_commentatori_o_terzi | 22 | 52 |
| **totale con insulto** | 46 | 110 |

## Ripetibilità di antigravity (stesso campione, due esecuzioni, n = 110)

| etichetta | accordo | κ |
|---|---|---|
| stance | 83% | 0.77 |
| focus | 85% | 0.77 |
| insulto_verso | 95% | 0.85 |
