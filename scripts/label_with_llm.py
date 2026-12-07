#!/usr/bin/env python3
"""Etichetta i commenti con un LLM locale o remoto che espone un'API compatibile OpenAI
(llama.cpp `llama-server`, Ollama, LM Studio, vLLM...). Solo libreria standard.

Uso:
  python3 -I scripts/label_with_llm.py --input input_sample.csv --codebook CODEBOOK.md \
      --model NOME_MODELLO --url http://localhost:8080/v1/chat/completions --out output_labels.csv

Ollama:     --url http://localhost:11434/v1/chat/completions
LM Studio:  --url http://localhost:1234/v1/chat/completions
Greedy (temperature 0) e seed fisso per massimizzare la ripetibilità. Scrive anche <out>.meta.json
con modello, parametri e data. Righe con risposta non valida dopo i tentativi restano marcate in <out>.errors.csv.
"""
import argparse, csv, datetime, json, re, sys, urllib.request

STANCE = {"pro_yasmina","pro_esmeralda","neutro_o_entrambe","tema_senza_schierarsi","off_topic"}
FOCUS = {"argomenti","persona","entrambi","ambiguo_o_n/a"}
INS = {"","esmeralda","yasmina","entrambe","femminismo/femministe","altri_commentatori_o_terzi"}

SYSTEM = """Sei un codificatore di commenti pubblici in italiano sul dialogo tra Yasmina Pani e Esmeralda Moretti.
Segui il CODEBOOK seguente alla lettera.

{codebook}

Rispondi SOLO con un oggetto JSON su una riga, senza altro testo, con queste chiavi:
{{"stance": "...", "focus": "...", "insulto_verso": "...", "motivazione_breve": "max 12 parole"}}
Valori ammessi: stance in {stance}; focus in {focus}; insulto_verso in {ins} (stringa vuota se non c'è insulto)."""

def call(url, model, system, user, key):
    body = {"model": model, "temperature": 0, "seed": 0, "max_tokens": 300,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    req = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json", "Authorization": f"Bearer {key}"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.load(r)["choices"][0]["message"]["content"]

def parse(txt):
    txt = re.sub(r"<think>.*?</think>", "", txt, flags=re.S)  # modelli "thinking"
    m = re.search(r"\{.*\}", txt, flags=re.S)
    if not m: return None
    try: d = json.loads(m.group(0))
    except Exception: return None
    if d.get("stance") in STANCE and d.get("focus") in FOCUS and (d.get("insulto_verso") or "") in INS:
        d["insulto_verso"] = d.get("insulto_verso") or ""
        return d
    return None

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--input", required=True); a.add_argument("--codebook", required=True)
    a.add_argument("--model", required=True); a.add_argument("--url", required=True)
    a.add_argument("--out", required=True); a.add_argument("--key", default="none"); a.add_argument("--tries", type=int, default=3)
    a = a.parse_args()
    system = SYSTEM.format(codebook=open(a.codebook, encoding="utf-8").read(), stance=sorted(STANCE), focus=sorted(FOCUS), ins=sorted(INS - {""}))
    rows = list(csv.DictReader(open(a.input, encoding="utf-8-sig")))
    ok, bad = [], []
    for i, r in enumerate(rows, 1):
        user = (f"Contesto (commento a cui risponde, solo per capire): {r['contesto_commento_principale']}\n" if r.get("contesto_commento_principale") else "") + f"Commento da etichettare:\n{r['testo']}"
        d = None
        for _ in range(a.tries):
            try: d = parse(call(a.url, a.model, system, user, a.key))
            except Exception as e: print("errore chiamata:", e, file=sys.stderr)
            if d: break
        if d: ok.append([r["comment_id"], d["stance"], d["focus"], d["insulto_verso"], d.get("motivazione_breve", "")])
        else: bad.append([r["comment_id"]])
        print(f"{i}/{len(rows)}", "ok" if d else "NON VALIDO", flush=True)
    csv.writer(open(a.out, "w", newline="", encoding="utf-8")).writerows([["comment_id","stance","focus","insulto_verso","motivazione_breve"]] + ok)
    if bad: csv.writer(open(a.out + ".errors.csv", "w", newline="")).writerows([["comment_id"]] + bad)
    json.dump({"model": a.model, "url": a.url, "temperature": 0, "seed": 0, "date": datetime.date.today().isoformat(), "n_ok": len(ok), "n_bad": len(bad)},
              open(a.out + ".meta.json", "w"), indent=1)
    print(f"finito: {len(ok)} validi, {len(bad)} non validi")
main()
