# Codebook

Ogni commento riceve tre etichette. Si codifica **il singolo commento** (per le risposte, il commento a cui rispondono è dato come contesto).

## 1. `stance` — da che parte sta chi scrive

| valore | quando |
|---|---|
| `pro_yasmina` | difende, elogia o dà ragione a Yasmina Pani, oppure critica Esmeralda Moretti (anche senza nominare Yasmina) |
| `pro_esmeralda` | difende, elogia o dà ragione a Esmeralda Moretti, oppure critica Yasmina |
| `neutro_o_entrambe` | critica o elogia entrambe, o dà un giudizio misto senza schierarsi |
| `tema_senza_schierarsi` | parla del tema (femminismo, antisessismo, dati, esperienze) senza giudicare le due persone |
| `off_topic` | battute, emoji, saluti, commenti sul formato/audio/moderatore, spam, altro |

Regola di prevalenza: se un commento elogia una e critica l'altra, vale la direzione del giudizio più forte. Nel dubbio tra due valori, `neutro_o_entrambe` solo se il testo è davvero bilanciato.

## 2. `focus` — su cosa verte il giudizio

| valore | quando |
|---|---|
| `argomenti` | si discutono tesi, dati, ragionamenti, modo di argomentare |
| `persona` | si parla di aspetto, voce, tono, carattere, intelligenza, competenze o intenzioni della persona |
| `entrambi` | le due cose nello stesso commento |
| `ambiguo_o_n/a` | non si capisce, o non c'è un giudizio (es. off_topic) |

## 3. `insulto_verso` — chi viene insultato

Insulto = espressione denigratoria, dispregiativa o di scherno diretta a persone o gruppi. La critica dura ma argomentata **non** è un insulto. Vuoto se non c'è insulto. Valori:

`esmeralda` · `yasmina` · `entrambe` · `femminismo/femministe` · `altri_commentatori_o_terzi`

Se ci sono più bersagli, si sceglie il principale (le due protagoniste hanno la precedenza sui terzi).

## Note operative
- Ironia e sarcasmo: si legge l'intento più probabile; se resta incerto, `ambiguo_o_n/a`.
- I complimenti a terzi (es. a chi fa una domanda nel video) non sono insulti e non spostano la stance.
- Un commento non è un'opinione di una persona intera: un utente può avere più commenti con stance diverse.
