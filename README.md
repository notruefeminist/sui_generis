# Commenti al dialogo Pani–Moretti ("Sui Generis", Torino): replication package

Analisi della ricezione pubblica del dialogo tra Yasmina Pani e Esmeralda Moretti, a partire dai commenti
al video su YouTube e al reel di Yasmina su Instagram. Domanda di partenza: c'è stata una "shitstorm"
contro una delle due?  **Questo repository contiene i dati, il codebook, le etichette e gli script per
rifare l'analisi e controllarla.**

> Le etichette sono state assegnate da un modello (Claude) e controllate a mano su un campione.
> Non sono verità: vedi `analysis/` per l'accordo con le etichette umane e i limiti.

## Contenuto
| cartella | cosa c'è |
|---|---|
| `CODEBOOK.md` | definizioni di stance, focus, insulto |
| `data/` | commenti **pseudonimizzati** (YouTube 497, Instagram 72) |
| `labels/run1_claude/` | prima analisi (dataset parziale, senza codebook scritto) |
| `labels/run2_claude/` | seconda analisi, con codebook, su tutto il dataset |
| `labels/human/`  | campione casuale (110) con etichette di Claude, riviste a mano |
| `scripts/` | download → dataset → analisi → confronto umano/Claude |
| `analysis/` | tabelle (`results.md`) ed esito della revisione umana (`human_review.md`) |

## Come è stato raccolto
- **YouTube** (video `ad--4oayuvc`): `yt-dlp --skip-download --write-comments`. Con `comment_sort=top` YouTube si
  ferma a 400 commenti; con `comment_sort=new` arriva a 497. Il dataset è l'unione (497).
- **Instagram** (post `DgiEr8dIKRd`): API web privata con cookie di sessione, via lo script `ig-comments`
  (repo separato dell'autrice). 72 commenti raccolti il 7/12/2026; i commenti nascosti o filtrati da Instagram
  non sono recuperabili (la prima run ne contava 5 in più nel totale dichiarato).
- Raccolta: 30 novembre – 7 dicembre 2026. I commenti cambiano nel tempo; non si vedono quelli cancellati.

## Privacy
Commenti pubblici, ma sono dati personali di terzi. I nomi utente sono sostituiti da `yt_uNNN` / `ig_uNNN`,
le @menzioni da pseudonimi, e sono stati rimossi nomi completi, foto e link ai profili. Restano in chiaro solo gli
account delle due protagoniste. **Il testo dei commenti non può essere reso davvero anonimo**: chi cerca la frase
online può ritrovare l'autore. Se sei l'autore di un commento e vuoi che sia rimosso, apri una issue.
I dati grezzi con i nomi reali non sono nel repository.

## Rifare l'analisi
```bash
python3 -I scripts/analyze.py          # tabelle Run 2 e accordo Run 1 vs Run 2  -> analysis/results.md
python3 -I scripts/make_sample.py      # ri-estrae il campione (seed fisso)
python3 -I scripts/compare_human.py    # esito della revisione umana (review_sheet.csv)
```
`scripts/build_dataset.py` ricostruisce `data/` dai dati grezzi, che per privacy non sono pubblicati: chi vuole
replicare da zero deve riscaricarli (comandi sopra) e può ottenere pseudonimi diversi.

## Limiti
- Revisione umana: una sola persona, su etichette già proposte da Claude (ancoraggio). La quota di conferma è una stima per eccesso, non un accordo indipendente: nessun κ.
- Run 1 e Run 2 sono dello stesso modello: l'accordo tra le due misura stabilità, non correttezza.
- Un commento non è una persona: pochi account scrivono molti commenti.
- Campione = chi commenta, non il pubblico. Nessun dato su altre piattaforme, storie o messaggi privati.
- "Shitstorm" non ha una definizione operativa condivisa: il repo fornisce i dati, non il verdetto.

## Licenza
- Codice (`scripts/`): MIT (`LICENSE`).
- Etichette, codebook, analisi: CC BY 4.0 (`LICENSE-DATA.md`). I testi dei commenti restano degli autori originali.

## Controlli con altri modelli
Secondo codificatore indipendente (Antigravity/Gemini) sul campione di 110, senza vedere le etichette di Claude:
`labels/antigravity/`, confronto in `analysis/antigravity_vs_claude.md` (script `scripts/compare_models.py`).
