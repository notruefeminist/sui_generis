# Run 1 (Claude, senza codebook scritto)

Prima analisi, fatta a mano da Claude leggendo i commenti, **prima** che esistesse un codebook formale
e quando il dataset era parziale (YouTube 400 commenti ordinati per "top", Instagram 60).
Resta qui per trasparenza: la Run 2 (`../run2_claude/`) usa il codebook scritto e il dataset completo.

- `youtube_labels_run1.csv`, `instagram_labels_run1.csv`: solo etichette; il testo (pseudonimizzato) si ricava da `dati/` tramite `comment_id`.
- Nota storica: la Run 1 ebbe uno slittamento di indici su 166 righe (da idx 234), corretto prima delle tabelle finali.
