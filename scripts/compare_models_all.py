#!/usr/bin/env python3
"""Confronto del secondo modello (etichette indipendenti su TUTTO il dataset) con Claude (Run 2 + revisione umana),
più ripetibilità del secondo modello (campione fatto due volte).
Uso: python3 -I scripts/compare_models_all.py etichette/antigravity/all_labels_antigravity.csv antigravity
Output: analisi/<nome>_tutto_il_dataset.md"""
import csv, sys, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
src, name = sys.argv[1], sys.argv[2]
def rd(p): return list(csv.DictReader(open(ROOT/p, encoding="utf-8-sig")))
other = {r["comment_id"]: r for r in rd(src)}
review = {r["comment_id"]: r for r in rd("etichette/human/review_sheet.csv")}
claude, plat = {}, {}
for p in ("youtube", "instagram"):
    for r in rd(f"etichette/run2_claude/{p}_labels_run2.csv"):
        claude[r["comment_id"]] = dict(r); plat[r["comment_id"]] = p
for i, rv in review.items():                      # dopo la revisione umana
    for k, kk in (("stance","stance"),("focus","focus"),("insulto_verso","insulto")):
        if rv[f"{kk}_umano"].strip(): claude[i][k] = rv[f"{kk}_umano"].strip()
def kappa(a, b):
    n = len(a); po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = collections.Counter(a), collections.Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n**2
    return po, (po - pe) / (1 - pe) if pe < 1 else float("nan")
ids = [i for i in claude if i in other]
out = [f"# {name} vs Claude su tutto il dataset (n = {len(ids)})\n"]
for label, sel in (("Totale", ids), ("YouTube", [i for i in ids if plat[i]=="youtube"]), ("Instagram", [i for i in ids if plat[i]=="instagram"])):
    out.append(f"## {label} (n = {len(sel)})\n\n| etichetta | accordo grezzo | κ |\n|---|---|---|")
    for k in ("stance", "focus", "insulto_verso"):
        po, kp = kappa([other[i][k].strip() for i in sel], [claude[i][k] for i in sel])
        out.append(f"| {k} | {po:.0%} | {kp:.2f} |")
    out.append("")
out.append("## Distribuzione della stance\n\n| stance | Claude | " + name + " |\n|---|---|---|")
for s in ["pro_yasmina","pro_esmeralda","neutro_o_entrambe","tema_senza_schierarsi","off_topic"]:
    out.append(f"| {s} | {sum(1 for i in ids if claude[i]['stance']==s)} | {sum(1 for i in ids if other[i]['stance'].strip()==s)} |")
both = [i for i in ids if other[i]["stance"].strip() in ("pro_yasmina","pro_esmeralda") and claude[i]["stance"] in ("pro_yasmina","pro_esmeralda")]
out.append(f"\nQuando entrambi prendono posizione (n = {len(both)}): stessa direzione in {sum(other[i]['stance'].strip()==claude[i]['stance'] for i in both)}.")
cy, oy = sum(1 for i in ids if claude[i]['stance']=='pro_yasmina'), sum(1 for i in ids if other[i]['stance'].strip()=='pro_yasmina')
ce, oe = sum(1 for i in ids if claude[i]['stance']=='pro_esmeralda'), sum(1 for i in ids if other[i]['stance'].strip()=='pro_esmeralda')
out.append(f"Rapporto pro Yasmina / pro Esmeralda: Claude {cy}/{ce} = {cy/ce:.1f} · {name} {oy}/{oe} = {oy/oe:.1f}")
out.append("\n## Insulti per bersaglio (tutto il dataset)\n\n| bersaglio | Claude | " + name + " |\n|---|---|---|")
for t in ["esmeralda","yasmina","entrambe","femminismo/femministe","altri_commentatori_o_terzi"]:
    out.append(f"| {t} | {sum(1 for i in ids if claude[i]['insulto_verso']==t)} | {sum(1 for i in ids if other[i]['insulto_verso'].strip()==t)} |")
out.append(f"| **totale con insulto** | {sum(1 for i in ids if claude[i]['insulto_verso'])} | {sum(1 for i in ids if other[i]['insulto_verso'].strip())} |")
# ripetibilità del secondo modello: stesso campione etichettato due volte
sp = ROOT/"etichette/antigravity/sample_labels_antigravity.csv"
if sp.exists():
    first = {r["comment_id"]: r for r in rd("etichette/antigravity/sample_labels_antigravity.csv")}
    com = [i for i in first if i in other]
    out.append(f"\n## Ripetibilità di {name} (stesso campione, due esecuzioni, n = {len(com)})\n\n| etichetta | accordo | κ |\n|---|---|---|")
    for k in ("stance","focus","insulto_verso"):
        po, kp = kappa([first[i][k].strip() for i in com], [other[i][k].strip() for i in com])
        out.append(f"| {k} | {po:.0%} | {kp:.2f} |")
(ROOT/"analisi"/f"{name}_tutto_il_dataset.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
