#!/usr/bin/env python3
"""Tabelle della Run 2 + confronto Run 1 vs Run 2 sui commenti in comune.
Uso: python3 -I scripts/analyze.py   ->  analisi/results.md"""
import csv, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
STANCES = ["pro_yasmina","pro_esmeralda","neutro_o_entrambe","tema_senza_schierarsi","off_topic"]
FOCI = ["argomenti","persona","entrambi","ambiguo_o_n/a"]
INS = ["esmeralda","yasmina","entrambe","femminismo/femministe","altri_commentatori_o_terzi"]

def rd(p): return {r["comment_id"]: r for r in csv.DictReader(open(ROOT/p, encoding="utf-8"))}
def norm(s): return "neutro_o_entrambe" if s == "neutro_o_critico_misto" else s

out = ["# Risultati (generati da scripts/analyze.py)\n"]
for plat in ("youtube","instagram"):
    r2 = rd(f"etichette/run2_claude/{plat}_labels_run2.csv"); r1 = rd(f"etichette/run1_claude/{plat}_labels_run1.csv")
    data = rd(f"dati/{plat}_comments.csv")
    n = len(r2)
    out.append(f"\n## {plat.capitalize()} — Run 2 (n = {n})\n")
    out.append("### Stance × focus\n\n| stance | " + " | ".join(FOCI) + " | totale | % |\n|---|" + "---|"*(len(FOCI)+2))
    for s in STANCES:
        row = [sum(1 for r in r2.values() if r["stance"]==s and r["focus"]==f) for f in FOCI]
        out.append(f"| {s} | " + " | ".join(map(str,row)) + f" | {sum(row)} | {100*sum(row)/n:.0f}% |")
    tot = [sum(1 for r in r2.values() if r["focus"]==f) for f in FOCI]
    out.append("| **totale** | " + " | ".join(map(str,tot)) + f" | {n} | |")
    c = collections.Counter(r["insulto_verso"] for r in r2.values() if r["insulto_verso"])
    out.append("\n### Insulti per bersaglio\n\n" + "\n".join(f"- {k}: {c.get(k,0)}" for k in INS) + f"\n- **commenti con insulto: {sum(c.values())} ({100*sum(c.values())/n:.1f}%)**")
    # Run1 vs Run2 sui commenti in comune
    common = [i for i in r1 if i in r2]
    out.append(f"\n### Accordo Run 1 vs Run 2 (n comuni = {len(common)})\n")
    for k in ("stance","focus","insulto_verso"):
        agree = sum(1 for i in common if norm(r1[i][k]) == norm(r2[i][k]))
        out.append(f"- {k}: {agree}/{len(common)} = {100*agree/len(common):.0f}%")
    # stance Y vs E: solo quando schierati
    out.append(f"\nDistribuzione stance Run 1 (stessi commenti): " + ", ".join(f"{s}={sum(1 for i in common if norm(r1[i]['stance'])==s)}" for s in STANCES))
    out.append(f"Distribuzione stance Run 2 (stessi commenti): " + ", ".join(f"{s}={sum(1 for i in common if r2[i]['stance']==s)}" for s in STANCES))
(ROOT/"analisi"/"results.md").write_text("\n".join(out)+"\n", encoding="utf-8")
print("\n".join(out))
