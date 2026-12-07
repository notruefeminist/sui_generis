# Prompt usato con il secondo modello

Il secondo modello ha lavorato in una cartella pulita che conteneva solo `CODEBOOK.md` (identico a quello di questo
repository) e il file di input senza etichette (`comment_id`, `contesto_commento_principale`, `testo`).
Prima esecuzione: campione di 110 commenti (`input_sample.csv`). Seconda esecuzione: tutti i 569 (`input_all.csv`),
con la sola aggiunta della riga sui blocchi da 50 e del numero di righe. Qui sotto la versione per tutto il dataset;
quella per il campione è identica, con `input_sample.csv`, `output_labels.csv` e 110 al posto di 569.

```
Sei un secondo codificatore indipendente in uno studio sulla ricezione pubblica di un dialogo
tra Yasmina Pani (antisessista) ed Esmeralda Moretti (filosofa e divulgatrice). Devi etichettare
commenti pubblici scritti in italiano sotto un video YouTube e un reel Instagram sul dialogo.

REGOLE
- Lavora solo con CODEBOOK.md e input_all.csv. Non leggere altri file o cartelle, non cercare
  i commenti online, non usare altre fonti.
- Segui il CODEBOOK alla lettera: stance, focus, insulto_verso, con i valori esatti indicati.
- Etichetta ogni commento da solo, in base al suo testo. La colonna "contesto_commento_principale"
  serve solo per capire a chi risponde un commento: non etichettare il contesto.
- Se un commento è ambiguo, scegli il valore più probabile secondo il codebook. Non lasciare righe vuote.
- Se il commento non ha insulti, lascia insulto_verso vuoto.
- Sono 569 righe: lavora a blocchi di circa 50, aggiungendo ogni blocco a output_all_labels.csv.
  Non saltare righe e non interrompere il lavoro prima della fine.

OUTPUT
Scrivi output_all_labels.csv con queste colonne, nello stesso ordine di input_all.csv e con una riga
per ogni riga dell'input (569 righe di dati più l'intestazione):
comment_id,stance,focus,insulto_verso,motivazione_breve
La motivazione_breve è al massimo 12 parole.

Valori ammessi:
stance: pro_yasmina | pro_esmeralda | neutro_o_entrambe | tema_senza_schierarsi | off_topic
focus: argomenti | persona | entrambi | ambiguo_o_n/a
insulto_verso: esmeralda | yasmina | entrambe | femminismo/femministe | altri_commentatori_o_terzi | (vuoto)

Alla fine controlla che il file abbia 569 righe di dati, che i comment_id corrispondano a quelli
dell'input, in ordine e senza duplicati, e che ogni valore sia tra quelli ammessi. Dimmi poi quante
righe hai scritto.
```
