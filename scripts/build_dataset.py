#!/usr/bin/env python3
"""Costruisce i dataset pubblici (pseudonimizzati) a partire dai dati grezzi in raw/.

Uso:  python3 -I scripts/build_dataset.py
Input (locali, NON pubblicati): raw/yt_top.json, raw/yt_new.json, raw/ig_yasmina.json
Output: data/youtube_comments.csv, data/instagram_comments.csv
Pseudonimizzazione:
  - ogni autore -> yt_uNNN / ig_uNNN (numerazione per ordine cronologico del primo commento)
  - @menzioni di altri autori nel testo -> pseudonimo; menzioni di account sconosciuti -> @[account]
  - restano in chiaro solo gli account delle due protagoniste (PUBLIC_FIGURES)
  - nome completo, foto e URL dei profili NON sono inclusi
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW, OUT = ROOT / "raw", ROOT / "data"
# Nomi propri da oscurare nei testi (persone che non sono le protagoniste). L'elenco sta in un file locale
# NON pubblicato (raw/name_scrub.txt, un nome per riga), per non riportare quei nomi nel repository.
_f = ROOT / "raw" / "name_scrub.txt"
NAME_SCRUB = [l.strip() for l in _f.read_text(encoding="utf-8").splitlines() if l.strip()] if _f.exists() else []
PUBLIC_FIGURES = {"yasminapani", "esme_psithurisma"}  # account pubblici delle protagoniste

def load_youtube():
    top = json.load(open(RAW / "yt_top.json"))["comments"]
    new = json.load(open(RAW / "yt_new.json"))["comments"]
    by_id = {c["id"]: c for c in top}
    only_top = [i for i in by_id if i not in {c["id"] for c in new}]
    assert not only_top, f"{len(only_top)} commenti presenti solo nella run 'top'"
    for c in new:
        by_id.setdefault(c["id"], c)
    rows = []
    for c in by_id.values():
        rows.append(dict(
            comment_id=c["id"],
            thread_root=c["id"] if c["parent"] == "root" else c["parent"],
            tipo="principale" if c["parent"] == "root" else "risposta",
            author_raw=c["author"].lstrip("@"),
            timestamp=int(c["timestamp"]),
            likes=int(c.get("like_count") or 0),
            text=c["text"],
            in_run_top=int(c["id"] in {x["id"] for x in top}),
        ))
    return rows

def load_instagram():
    d = json.load(open(RAW / "ig_yasmina.json"))
    rows = []
    for c in d["comments"].values():
        rows.append(dict(
            comment_id=c["id"],
            thread_root=c["parentId"] or c["id"],
            tipo="risposta" if c["parentId"] else "principale",
            author_raw=c["username"],
            timestamp=int(c["createdAt"]),
            likes=int(c.get("likes") or 0),
            text=c["text"] or "",
            in_run_top="",
        ))
    return rows

def pseudonymise(rows, prefix):
    rows.sort(key=lambda r: (r["timestamp"], r["comment_id"]))
    mapping = {}
    for r in rows:
        a = r["author_raw"]
        if a.lower() in PUBLIC_FIGURES:
            mapping.setdefault(a, a)  # protagoniste: in chiaro
        else:
            mapping.setdefault(a, f"{prefix}_u{sum(1 for v in mapping.values() if v.startswith(prefix)) + 1:03d}")
    low = {k.lower(): v for k, v in mapping.items()}
    def sub(m):
        h = m.group(1)
        if h.lower() in PUBLIC_FIGURES: return "@" + h
        return "@" + low.get(h.lower(), "[account]")
    pat = re.compile(r"@([A-Za-z0-9_.\-]+[A-Za-z0-9_\-])")
    for r in rows:
        r["autore"] = mapping[r["author_raw"]]
        t = pat.sub(sub, r["text"])
        # nomi utente scritti senza @ (rari): sostituzione dei soli handle di almeno 6 caratteri
        for k, v in mapping.items():
            if len(k) >= 6 and k.lower() not in PUBLIC_FIGURES:
                t = re.sub(re.escape(k), v, t, flags=re.I)
        for nm in NAME_SCRUB:
            t = re.sub(re.escape(nm), "[nome]", t)
        r["testo"] = t
    return rows, mapping

def write(rows, path, extra):
    cols = ["comment_id", "thread_root", "tipo", "autore", "timestamp", "likes", *extra, "testo"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader(); w.writerows(rows)

if __name__ == "__main__":
    yt, ytmap = pseudonymise(load_youtube(), "yt")
    ig, igmap = pseudonymise(load_instagram(), "ig")
    write(yt, OUT / "youtube_comments.csv", ["in_run_top"])
    write(ig, OUT / "instagram_comments.csv", [])
    json.dump({"youtube": ytmap, "instagram": igmap}, open(RAW / "pseudonym_map.json", "w"), ensure_ascii=False, indent=1)
    print(f"YouTube: {len(yt)} commenti, {len(ytmap)} autori | Instagram: {len(ig)} commenti, {len(igmap)} autori")
