Sei un analista indipendente che lavora su commenti pubblici in italiano. Ti allego il file input_all.csv
(569 commenti: 497 sotto un video YouTube e 72 sotto un reel Instagram, anonimizzati) relativi a un dialogo
pubblico tenuto a Torino l'8 ottobre 2026 tra Yasmina Pani (antisessista) ed Esmeralda Moretti (filosofa e
divulgatrice). Colonne del file: comment_id, contesto_commento_principale (il commento a cui risponde un commento,
solo per capire il contesto; vuoto per i commenti principali), testo.

Devi fare due cose, in ordine: (A) etichettare ogni commento, (B) riassumere i risultati e valutare se si può parlare
di "shitstorm".

REGOLE
- Lavora solo con il file allegato e con queste istruzioni. Non cercare i commenti online e non usare altre fonti.
- Etichetta ogni commento da solo, in base al suo testo. Il contesto serve solo a capire a chi risponde.
- Se un commento è ambiguo, scegli il valore più probabile secondo il codebook. Non lasciare righe senza etichetta.

CODEBOOK
Ogni commento riceve tre etichette.

1. stance: da che parte sta chi scrive.
- pro_yasmina: difende, elogia o dà ragione a Yasmina Pani, oppure critica Esmeralda Moretti (anche senza nominare Yasmina)
- pro_esmeralda: difende, elogia o dà ragione a Esmeralda Moretti, oppure critica Yasmina
- neutro_o_entrambe: critica o elogia entrambe, o dà un giudizio misto senza schierarsi
- tema_senza_schierarsi: parla del tema (femminismo, antisessismo, dati, esperienze) senza giudicare le due persone
- off_topic: battute, emoji, saluti, commenti sul formato/audio/moderatore, spam, altro
Regola di prevalenza: se un commento elogia una e critica l'altra, vale la direzione del giudizio più forte.
Nel dubbio tra due valori, neutro_o_entrambe solo se il testo è davvero bilanciato.

2. focus: su cosa verte il giudizio.
- argomenti: si discutono tesi, dati, ragionamenti, modo di argomentare
- persona: si parla di aspetto, voce, tono, carattere, intelligenza, competenze o intenzioni della persona
- entrambi: le due cose nello stesso commento
- ambiguo_o_n/a: non si capisce, o non c'è un giudizio (es. off_topic)

3. insulto_verso: chi viene insultato. Insulto = espressione denigratoria, dispregiativa o di scherno diretta a
persone o gruppi. La critica dura ma argomentata NON è un insulto. Vuoto se non c'è insulto. Valori:
esmeralda | yasmina | entrambe | femminismo/femministe | altri_commentatori_o_terzi
Se ci sono più bersagli, scegli il principale (le due protagoniste hanno la precedenza sui terzi).

Note: ironia e sarcasmo, si legge l'intento più probabile; se resta incerto, ambiguo_o_n/a. I complimenti a terzi
(es. a chi fa una domanda nel video) non sono insulti e non spostano la stance. Un utente può avere più commenti con
stance diverse.

PARTE A: ETICHETTATURA
Produci un file CSV scaricabile (se puoi creare file) oppure un blocco di testo CSV, con intestazione e colonne:
comment_id,stance,focus,insulto_verso,motivazione_breve
una riga per ogni riga di input, nello stesso ordine, 569 righe di dati. motivazione_breve: al massimo 12 parole.
Valori ammessi: gli stessi del codebook, scritti esattamente così. insulto_verso vuoto se non c'è insulto.
Sono tante righe: lavora a blocchi di circa 100. Se non riesci a completare tutto in una risposta, fermati alla
fine di un blocco, dimmi a che riga sei arrivato e continua quando scrivo "continua", senza ripartire da capo.
Alla fine verifica: 569 righe di dati, comment_id uguali a quelli dell'input, in ordine, senza duplicati, valori
ammessi. Dimmi quante righe hai scritto e se hai riscontrato problemi.

PARTE B: RIASSUNTO E VALUTAZIONE
Solo dopo aver finito la Parte A, e basandoti solo sulle tue etichette:
1. Una tabella stance × focus, separata per YouTube (prime 497 righe) e Instagram (ultime 72), con i totali.
2. Il numero di commenti con un insulto e il bersaglio, separati per piattaforma.
3. Una valutazione motivata: nei commenti si può parlare di "shitstorm" ai danni di una delle due persone, oppure no?
   Esplicita quali criteri usi (per esempio volume, tono, bersagli, coordinamento, quota di insulti) e dove la
   decisione dipende da una soglia discutibile. Non c'è una risposta giusta: motiva.
4. I principali limiti dell'analisi (campione, chi commenta, assegnazione delle etichette, cosa non puoi sapere).
