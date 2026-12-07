#!/usr/bin/env python3
"""Esito della revisione umana del campione (etichette/human/review_sheet.csv).
Colonne *_umano vuote = la persona accetta l'etichetta di Claude; compilate = correzione.
Output: analisi/human_review.md (quota di etichette confermate, correzioni, matrici).
ATTENZIONE: le etichette erano pre-compilate da Claude, quindi la quota di conferma è una stima PER ECCESSO
(ancoraggio); non è un accordo indipendente e non si calcola κ."""
import csv, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(ROOT/"etichette/human/review_sheet.csv", encoding="utf-8-sig")))
out = [f"# Revisione umana del campione (n = {len(rows)})\n",
       "Etichette di Claude pre-compilate; la persona ha corretto solo dove in disaccordo. Quota di conferma = stima per eccesso (ancoraggio).\n"]
for k in ("stance", "focus", "insulto"):
    ch = [r for r in rows if r[f"{k}_umano"].strip()]
    out.append(f"## {k}\n\nConfermate: {len(rows)-len(ch)}/{len(rows)} ({(len(rows)-len(ch))/len(rows):.0%}) · corrette: {len(ch)}\n")
    if ch:
        m = collections.Counter((r[f"{k}_claude"] or "(nessuno)", r[f"{k}_umano"].strip()) for r in ch)
        out.append("| Claude → umano | n |\n|---|---|")
        out += [f"| {a} → {b} | {n} |" for (a, b), n in m.most_common()]
        out.append("")
out.append("## Correzioni nel dettaglio\n")
for r in rows:
    d = [f"{k}: {r[k+'_claude'] or '—'} → {r[k+'_umano']}" for k in ("stance","focus","insulto") if r[k+"_umano"].strip()]
    if d: out.append(f"- #{r['sample_id']} ({r['piattaforma']}) " + "; ".join(d) + (f" — nota: {r['note']}" if r["note"] else "") + f" — {r['testo'][:160]!r}")
(ROOT/"analisi"/"human_review.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
