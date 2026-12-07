# Dizionario dei dati

## `dati/commenti_etichettati.csv` — la tabella da aprire (una riga per commento)
Si apre con Excel, Numbers o Google Sheets (codifica UTF-8).

| colonna | significato |
|---|---|
| `piattaforma` | `youtube` o `instagram` |
| `comment_id` | codice del commento sulla piattaforma |
| `tipo` | `principale` (commento) o `risposta` (a un altro commento) |
| `autore` | pseudonimo (`yt_u012`, `ig_u007`); le protagoniste compaiono col loro account |
| `data_ora_utc` | data e ora in UTC. Per YouTube l'ora non è affidabile: la piattaforma dà solo il giorno |
| `likes` | like al momento della raccolta |
| `testo` | testo del commento (nomi utente e @menzioni anonimizzati) |
| `stance`, `focus`, `insulto_verso` | **etichetta finale**: seconda lettura di Claude, con le correzioni umane dove ci sono (vedi `CODEBOOK.md`) |
| `revisione_umana` | solo per i 110 commenti del campione: `confermata` o `corretta` |
| `*_antigravity` | etichette di un secondo modello (Gemini 4 Hydrogen, Medium, via Antigravity CLI) su tutti i commenti, date senza vedere le mie |
| `*_run1` | etichette della prima analisi di Claude (400 commenti YouTube + 60 Instagram) |

Valori di `stance`: `pro_yasmina`, `pro_esmeralda`, `neutro_o_entrambe`, `tema_senza_schierarsi`, `off_topic`.
Valori di `focus`: `argomenti`, `persona`, `entrambi`, `ambiguo_o_n/a`.
Valori di `insulto_verso` (vuoto = nessun insulto): `esmeralda`, `yasmina`, `entrambe`, `femminismo/femministe`, `altri_commentatori_o_terzi`.

## Altri file
- `dati/youtube_comments.csv`, `dati/instagram_comments.csv`: i soli commenti, senza etichette, con `thread_root` (il commento principale a cui appartiene una risposta).
- `etichette/run1_claude/`, `etichette/run2_claude/`: etichette per `comment_id`, una riga per commento.
- `etichette/human/review_sheet.csv`: campione di 110 con etichette di Claude e correzioni (`*_umano`, vuoto = confermata).
- `etichette/antigravity/all_labels_antigravity.csv`: etichette del secondo modello su tutti i 569 commenti, con una motivazione breve; `sample_labels_antigravity.csv`: la sua prima esecuzione sul solo campione.
- `analisi/`: tabelle e confronti generati dagli script (`results.md`, `human_review.md`, `antigravity_vs_claude.md`, `antigravity_tutto_il_dataset.md`).
