#!/usr/bin/env python3
"""Estrae il campione casuale (seed fisso) e prepara il foglio di REVISIONE UMANA:
le etichette Run 2 di Claude sono pre-compilate, la persona corregge solo dove non è d'accordo
(colonne *_umano; vuoto = d'accordo). Output: etichette/human/review_sheet.csv e review_sheet.md
NB: poiché le etichette sono proposte da Claude, l'accordo è soggetto ad ancoraggio (stima per eccesso)."""
import csv, random
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SEED, N_YT, N_IG = 20261207, 80, 30
random.seed(SEED)
def rd(p): return list(csv.DictReader(open(ROOT/p, encoding="utf-8")))
def lab(plat):
    return {r["comment_id"]: r for r in rd(f"etichette/run2_claude/{plat}_labels_run2.csv")}
import sys
if (ROOT/"etichette/human/review_sheet.csv").exists() and "--force" not in sys.argv:
    sys.exit("review_sheet.csv esiste già e contiene le correzioni umane: usa --force per sovrascriverlo")
rows = []
for plat, n in (("youtube", N_YT), ("instagram", N_IG)):
    data = rd(f"dati/{plat}_comments.csv"); byid = {r["comment_id"]: r for r in data}; L = lab(plat)
    for r in random.sample(data, n):
        ctx = ""
        if r["tipo"] == "risposta" and r["thread_root"] in byid:
            ctx = byid[r["thread_root"]]["testo"].replace("\n", " ")[:250]
        l = L[r["comment_id"]]
        rows.append(dict(piattaforma=plat, comment_id=r["comment_id"], contesto_commento_principale=ctx,
                         testo=r["testo"].replace("\n", " "), stance_claude=l["stance"], focus_claude=l["focus"],
                         insulto_claude=l["insulto_verso"], stance_umano="", focus_umano="", insulto_umano="", note=""))
random.shuffle(rows)
for i, r in enumerate(rows, 1): r["sample_id"] = i
(ROOT/"etichette"/"human").mkdir(parents=True, exist_ok=True)
cols = ["sample_id","piattaforma","comment_id","contesto_commento_principale","testo","stance_claude","focus_claude","insulto_claude","stance_umano","focus_umano","insulto_umano","note"]
with open(ROOT/"etichette/human/review_sheet.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
md = ["# Foglio di revisione (110 commenti)\n", "Per ogni commento: etichette proposte da Claude. Dì quali cambieresti.\n"]
for r in rows:
    ins = r["insulto_claude"] or "—"
    md.append(f"**#{r['sample_id']}** [{r['piattaforma'][:2].upper()}] " + (f"_(in risposta a: {r['contesto_commento_principale'][:90]}…)_ " if r["contesto_commento_principale"] else "") + f"\n> {r['testo'][:400]}\n\n`{r['stance_claude']}` · `{r['focus_claude']}` · insulto: `{ins}`\n")
(ROOT/"etichette/human/review_sheet.md").write_text("\n".join(md), encoding="utf-8")
print(len(rows), "commenti nel campione")
