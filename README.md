# Commenti al dialogo Pani–Moretti ("Sui Generis", Torino)

**C'è stata una "_shitstorm_"?** Questo repository contiene i dati, le regole di lettura, le etichette e gli script di
un'analisi dei commenti al dialogo tra Yasmina Pani e Esmeralda Moretti (video YouTube e reel Instagram; evento a Torino l'8 ottobre 2026), così che
chiunque possa controllarla, contestarla o rifarla.

> Le etichette le ha assegnate un modello (Claude), sono state riviste a mano su un campione e confrontate con un
> secondo modello. Non sono verità: leggi i [limiti](#limiti).

## Risultati in breve
Dati raccolti il 7 dicembre 2026: **497 commenti YouTube** e **72 Instagram**.

| | YouTube (497) | Instagram (72) |
|---|---|---|
| pro Yasmina | 264 (53%) | 39 (54%) |
| pro Esmeralda | 118 (24%) | 9 (12%) |
| sul tema, senza schierarsi | 56 (11%) | 2 (3%) |
| neutro / critico verso entrambe | 14 (3%) | 2 (3%) |
| fuori tema | 45 (9%) | 20 (28%) |
| commenti con un insulto | 42 (8,5%) | 2 (2,8%) |

Insulti su YouTube per bersaglio: 13 verso Esmeralda, 5 verso Yasmina, 21 verso altri commentatori o terzi, 2 verso il
femminismo, 1 verso entrambe (seconda lettura di Claude; con le correzioni della revisione umana gli insulti su YouTube
sono 44). Tabelle complete: [`analisi/results.md`](analisi/results.md).

**Quanto sono affidabili le etichette**
- Prima e seconda lettura di Claude (sui commenti in comune): stance 84%, focus 81%, insulti 90% di accordo.
- Revisione umana di 110 commenti: confermate 109 (stance), 110 (focus), 108 (insulto). Partendo dalle etichette di
  Claude la conferma è una stima per eccesso.
- Secondo modello (Gemini 4 Hydrogen, livello Medium, via Antigravity CLI), indipendente, che non ha visto le mie etichette:
  - sul campione di 110: stance 63% (κ 0,49), focus 78% (κ 0,66), insulto 91% (κ 0,62);
  - su **tutti i 569 commenti**: stance 58% (κ 0,45), focus 78% (κ 0,61), insulto 86% (κ 0,43). Quando entrambi i
    modelli prendono posizione, vanno nella stessa direzione 223 volte su 229. Rapporto pro Yasmina / pro Esmeralda:
    2,4 per Claude, 1,8 per il secondo modello;
  - **gli insulti sono il punto più sensibile**: il secondo modello ne segnala 110 contro i 46 di Claude (verso Esmeralda
    26 contro 13). La proporzione resta simile (circa metà verso altri commentatori), il livello assoluto no: dipende da
    dove si mette la soglia dell'insulto;
  - il secondo modello, rieseguito sullo stesso campione, si ripete al 83% (stance, κ 0,77).
- Terzo codificatore, Claude Opus 5.5 (Medium) in una sessione in incognito, senza vedere le etichette degli altri, su tutti i
  569 commenti: stance 68% con Claude (κ 0,54) e 71% con Gemini (κ 0,61); insulto 86% con Claude (κ 0,47) e 91% con Gemini
  (κ 0,74). Su YouTube trova 106 insulti (Claude 42, Gemini 102) e 2,3 pro Yasmina per ogni pro Esmeralda (Claude 2,2,
  Gemini 1,8). Quando prende posizione concorda con Claude sulla direzione 299 volte su 306. File in `etichette/opus/`
  (l'analisi in prosa, `analisi_opus.md`, è arrivata troncata nel punto "Limiti").
  Il disaccordo principale sulla stance: un commento che difende una tesi senza giudicare le persone, si schiera o no?
  Dettagli: [`analisi/antigravity_tutto_il_dataset.md`](analisi/antigravity_tutto_il_dataset.md).

Cosa se ne ricava sulla "_shitstorm_" non lo decide questo repository: i criteri non sono condivisi. I dati sono qui perché
ciascuno possa valutare.

## Per iniziare, senza saper programmare
1. Apri [`dati/commenti_etichettati.csv`](dati/commenti_etichettati.csv) e scaricalo (pulsante "Download raw file").
2. Aprilo con Excel, Numbers o Google Sheets: una riga per commento, con testo ed etichette.
3. Leggi il significato delle colonne in [`DIZIONARIO_DATI.md`](DIZIONARIO_DATI.md) e le regole in [`CODEBOOK.md`](CODEBOOK.md).
4. Non sei d'accordo con un'etichetta? Apri una *issue* indicando `comment_id` e cosa cambieresti.

## Cosa c'è dentro
| cartella o file | contenuto |
|---|---|
| `dati/commenti_etichettati.csv` | **la tabella principale**: testo + tutte le etichette |
| `DIZIONARIO_DATI.md` | significato di ogni colonna |
| `CODEBOOK.md` | definizioni di stance, focus e insulto |
| `dati/` | commenti anonimizzati (YouTube, Instagram) |
| `etichette/run1_claude/` | prima analisi (dataset parziale, senza codebook scritto) |
| `etichette/run2_claude/` | seconda analisi, con codebook, su tutto il dataset |
| `etichette/human/` | campione di 110 commenti con le correzioni umane |
| `etichette/opus/` | etichette e analisi del terzo modello (Claude Opus 5.5) |
| `etichette/antigravity/` | etichette del secondo modello: sul campione e su tutti i commenti |
| `analisi/` | tabelle e confronti |
| `scripts/` | script per scaricare, costruire, analizzare e confrontare |

## Come sono stati raccolti i dati
- **YouTube** (video `ad--4oayuvc`): `yt-dlp --skip-download --write-comments`. Con `comment_sort=top` YouTube si
  ferma a 400 commenti; con `comment_sort=new` arriva a 497. Il dataset è l'unione.
- **Instagram** (post `DgiEr8dIKRd`): API web privata con cookie di sessione, tramite uno script di esportazione
  (non incluso). 72 commenti. I commenti nascosti o filtrati dalla piattaforma non sono recuperabili.
- Istantanea del 30 novembre – 7 dicembre 2026: i commenti cambiano e quelli cancellati non si vedono.

## Modelli usati
| ruolo | modello | strumento | quando | note |
|---|---|---|---|---|
| Etichettatura Run 1 e Run 2, revisione assistita | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | Claude Code | 7 dicembre 2026 | livello di ragionamento non registrato; la Run 1 è della stessa sessione di lavoro, ma il modello di quella run non è registrato in modo esplicito |
| Terzo codificatore indipendente | Claude Opus 5.5 (Medium) | sessione in incognito | 7 dicembre 2026 | un'esecuzione sui 569 commenti, con lo stesso codebook; il prompt è in `etichette/opus/PROMPT.md` |
| Secondo codificatore indipendente | Gemini 4 Hydrogen (Medium) | Antigravity CLI | 7 dicembre 2026 | due esecuzioni: campione di 110 e tutti i 569 commenti; prompt in [`etichette/antigravity/PROMPT.md`](etichette/antigravity/PROMPT.md); parametri di campionamento non controllabili |

Entrambi i modelli hanno usato lo stesso codebook. Il secondo modello non ha visto le etichette di Claude. Le versioni dei
modelli possono essere ritirate o cambiare: le etichette prodotte sono salvate in questo repository proprio per questo.

## Privacy
Commenti pubblici, ma dati personali di terzi. Nomi utente e @menzioni sono sostituiti da pseudonimi (`yt_uNNN`,
`ig_uNNN`); nomi completi, foto e link ai profili sono rimossi, e alcuni nomi propri citati nei testi sono oscurati.
Restano in chiaro solo gli account delle due protagoniste. **Il testo non si può rendere davvero anonimo**: chi cerca una
frase online può ritrovare l'autore. Se sei l'autore di un commento e vuoi toglierlo, apri una issue. I dati grezzi con i
nomi reali non sono nel repository.

## Replicare l'analisi
Servono solo Python 3 e nessuna libreria esterna.
```bash
python3 -I scripts/build_merged.py       # ricostruisce dati/commenti_etichettati.csv
python3 -I scripts/analyze.py            # tabelle e confronto Run 1 vs Run 2 -> analisi/results.md
python3 -I scripts/compare_human.py      # esito della revisione umana -> analisi/human_review.md
python3 -I scripts/compare_models.py etichette/antigravity/sample_labels_antigravity.csv antigravity       # sul campione
python3 -I scripts/compare_models_all.py etichette/antigravity/all_labels_antigravity.csv antigravity       # su tutto il dataset
python3 -I scripts/label_with_llm.py ... # etichetta con un LLM locale o remoto (vedi l'intestazione dello script)
```
`scripts/build_dataset.py` ricostruisce `dati/` dai dati grezzi, che per privacy non sono pubblicati: chi vuole
replicare tutto da zero deve riscaricarli e potrà ottenere pseudonimi diversi.

## Limiti
- Revisione umana: una sola persona, su etichette già proposte da Claude (ancoraggio), su 110 commenti.
- Il secondo modello è uno solo e il confronto riguarda solo il campione.
- Run 1 e Run 2 sono dello stesso modello: il loro accordo misura la stabilità, non la correttezza.
- Un commento non è una persona: pochi account scrivono molti commenti.
- Chi commenta non rappresenta il pubblico. Non ci sono dati su altre piattaforme, storie o messaggi privati.
- "_shitstorm_" non ha una definizione operativa condivisa.

## Licenza
Codice (`scripts/`): MIT (`LICENSE`). Etichette, codebook e analisi: CC BY 4.0 (`LICENSE-DATA.md`). I testi dei
commenti restano degli autori originali. Analisi e codice prodotti con l'aiuto di Claude.
