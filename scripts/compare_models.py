#!/usr/bin/env python3
"""Confronto tra un secondo modello (etichette indipendenti sul campione) e Claude Run 2 / revisione umana.
Uso: python3 -I scripts/compare_models.py etichette/<modello>/sample_labels_<modello>.csv <nome>
Output: analisi/<nome>_vs_claude.md"""
import csv, sys, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
src, name = sys.argv[1], sys.argv[2]
def rd(p): return list(csv.DictReader(open(ROOT/p, encoding="utf-8-sig")))
other = {r["comment_id"]: r for r in rd(src)}
review = {r["comment_id"]: r for r in rd("etichette/human/review_sheet.csv")}
text = {r["comment_id"]: r["testo"] for p in ("youtube","instagram") for r in rd(f"dati/{p}_comments.csv")}
V = {"stance":{"pro_yasmina","pro_esmeralda","neutro_o_entrambe","tema_senza_schierarsi","off_topic"},
     "focus":{"argomenti","persona","entrambi","ambiguo_o_n/a"},
     "insulto_verso":{"","esmeralda","yasmina","entrambe","femminismo/femministe","altri_commentatori_o_terzi"}}
ids = [i for i in review if i in other]
missing = [i for i in review if i not in other]
invalid = [(i,k,other[i][k]) for i in ids for k in V if other[i][k].strip() not in V[k]]
def final(i, k):  # etichetta Claude dopo revisione umana
    r = review[i]; kk = "insulto" if k == "insulto_verso" else k
    return (r[f"{kk}_umano"].strip() or r[f"{kk}_claude"])
def kappa(a, b):
    n=len(a); po=sum(x==y for x,y in zip(a,b))/n
    ca,cb=collections.Counter(a),collections.Counter(b)
    pe=sum(ca[k]*cb[k] for k in set(ca)|set(cb))/n**2
    return po,(po-pe)/(1-pe) if pe<1 else float("nan")
out=[f"# {name} vs Claude (Run 2 dopo revisione umana) — n = {len(ids)}\n",
     f"Righe mancanti: {len(missing)} · valori non ammessi: {len(invalid)}\n"]
for k in V:
    a=[other[i][k].strip() for i in ids]; b=[final(i,k) for i in ids]
    po,kp=kappa(a,b); labs=sorted(set(a)|set(b))
    out.append(f"## {k}\n\nAccordo grezzo {po:.0%} · Cohen's κ {kp:.2f}\n")
    out.append(f"Righe = {name}, colonne = Claude\n\n| | "+" | ".join(l or '(nessuno)' for l in labs)+" |\n|---|"+"---|"*len(labs))
    for x in labs: out.append(f"| {x or '(nessuno)'} | "+" | ".join(str(sum(1 for p,q in zip(a,b) if p==x and q==y)) for y in labs)+" |")
    out.append("")
out.append("## Disaccordi su stance\n")
for i in ids:
    if other[i]["stance"].strip()!=final(i,"stance"):
        out.append(f"- {name}={other[i]['stance']} · Claude={final(i,'stance')} — {text[i][:170]!r} — motivo {name}: {other[i].get('motivazione_breve','')}")
(ROOT/"analisi"/f"{name}_vs_claude.md").write_text("\n".join(out)+"\n",encoding="utf-8")
print("\n".join(out))
