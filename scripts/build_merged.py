#!/usr/bin/env python3
"""Costruisce dati/commenti_etichettati.csv: UNA tabella con testo e tutte le etichette, da aprire in Excel/Fogli.
Uso: python3 -I scripts/build_merged.py"""
import csv, datetime
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
def rd(p): return list(csv.DictReader(open(ROOT/p, encoding="utf-8-sig")))
def lab(p): return {r["comment_id"]: r for r in rd(p)}
review = lab("etichette/human/review_sheet.csv")
ag = lab("etichette/antigravity/sample_labels_antigravity.csv")
cols = ["piattaforma","comment_id","tipo","autore","data_ora_utc","likes","testo",
        "stance","focus","insulto_verso","revisione_umana","stance_antigravity","focus_antigravity","insulto_antigravity",
        "stance_run1","focus_run1","insulto_run1"]
rows = []
for plat in ("youtube", "instagram"):
    r1 = lab(f"etichette/run1_claude/{plat}_labels_run1.csv"); r2 = lab(f"etichette/run2_claude/{plat}_labels_run2.csv")
    for c in rd(f"dati/{plat}_comments.csv"):
        i = c["comment_id"]; l2 = r2[i]; rv = review.get(i)
        st, fo, ins = l2["stance"], l2["focus"], l2["insulto_verso"]
        corretto = ""
        if rv:
            corretto = "corretta" if any(rv[k].strip() for k in ("stance_umano","focus_umano","insulto_umano")) else "confermata"
            st = rv["stance_umano"].strip() or st; fo = rv["focus_umano"].strip() or fo; ins = rv["insulto_umano"].strip() or ins
        a = ag.get(i, {}); o = r1.get(i, {})
        rows.append(dict(piattaforma=plat, comment_id=i, tipo=c["tipo"], autore=c["autore"],
            data_ora_utc=datetime.datetime.fromtimestamp(int(c["timestamp"]), datetime.UTC).strftime("%Y-%m-%d %H:%M"),
            likes=c["likes"], testo=c["testo"], stance=st, focus=fo, insulto_verso=ins, revisione_umana=corretto,
            stance_antigravity=a.get("stance",""), focus_antigravity=a.get("focus",""), insulto_antigravity=a.get("insulto_verso",""),
            stance_run1=o.get("stance",""), focus_run1=o.get("focus",""), insulto_run1=o.get("insulto_verso","")))
with open(ROOT/"dati"/"commenti_etichettati.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
print(len(rows), "righe")
