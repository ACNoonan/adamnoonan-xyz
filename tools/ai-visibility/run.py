#!/usr/bin/env python3
"""Ask a frozen list of questions to a search-enabled model and record whether
the answer names Adam, names the work, or cites his pages.

  python3 run.py ask --out before.jsonl [--runs 3] [--model openai/gpt-5.6-luna] [--cap 3.00]
  python3 run.py report before.jsonl [after.jsonl]

`ask` needs OPENROUTER_API_KEY and stops before the spend passes --cap (USD).
`report` reads stored answers only and costs nothing. Questions are the unit
that gets resampled, because runs of one question are not independent.
"""
import argparse, json, os, random, re, sys, time, urllib.request
from pathlib import Path

HERE = Path(__file__).parent
OWN_SITE = "adamnoonan.xyz"
OWNED = ["adamnoonan.xyz", "github.com/acnoonan", "arxiv.org/abs/2608.21262",
         "pypi.org/project/surestop", "zenodo.22094768", "zenodo.org/records/22094768"]


def ask_one(model, q, key):
    body = {"model": model, "messages": [{"role": "user", "content": q}],
            "plugins": [{"id": "web"}], "usage": {"include": True}}
    req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions",
                                 data=json.dumps(body).encode(),
                                 headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        d = json.load(r)
    msg = d["choices"][0]["message"]
    urls = [a["url_citation"]["url"] for a in msg.get("annotations") or [] if a.get("type") == "url_citation"]
    return {"text": msg.get("content") or "", "urls": urls, "cost": (d.get("usage") or {}).get("cost") or 0.0}


def ask(args):
    key = os.environ.get("OPENROUTER_API_KEY") or sys.exit("OPENROUTER_API_KEY is not set")
    qs = json.loads((HERE / "questions.json").read_text())
    out = HERE / args.out
    done = {(r["id"], r["run"]) for r in map(json.loads, out.read_text().splitlines())} if out.exists() else set()
    spent = sum(json.loads(l)["cost"] for l in out.read_text().splitlines()) if out.exists() else 0.0
    with out.open("a") as f:
        for run in range(args.runs):
            for q in qs:
                if (q["id"], run) in done:
                    continue
                if spent >= args.cap:
                    sys.exit(f"stopped at the cap: ${spent:.2f} spent")
                try:
                    a = ask_one(args.model, q["q"], key)
                except Exception as e:  # one failed call should not lose the wave
                    print(f"{q['id']} run {run}: {e}", file=sys.stderr)
                    continue
                spent += a["cost"]
                f.write(json.dumps({"id": q["id"], "topic": q["topic"], "run": run, "model": args.model,
                                    "date": time.strftime("%Y-%m-%d"), "q": q["q"], **a}) + "\n")
                f.flush()
                print(f"{q['id']} run {run}: {len(a['urls'])} urls, ${spent:.2f} so far")


def score(row, terms):
    urls = " ".join(row["urls"]).lower()
    hit = lambda t: bool(re.search(rf"(?<![\w-]){re.escape(t)}(?![\w-])", row["text"], re.I))
    # terms[0] is Adam's name; the rest name the project, which a question may itself contain
    return {"searched": bool(row["urls"]), "named_adam": hit(terms[0]), "named_work": any(map(hit, terms[1:])),
            "cited_owned": any(o in urls for o in OWNED), "cited_site": OWN_SITE in urls}


def rates(path):
    terms = {q["id"]: q["terms"] for q in json.loads((HERE / "questions.json").read_text())}
    by_q = {}
    for row in map(json.loads, Path(path).read_text().splitlines()):
        by_q.setdefault(row["id"], []).append(score(row, terms[row["id"]]))
    return by_q


def summarise(by_q, metric, ids):
    vals = [s[metric] for i in ids for s in by_q[i]]
    return sum(vals) / len(vals)


def report(args):
    waves = [rates(p) for p in args.files]
    rng = random.Random(0)
    for metric in ["searched", "named_adam", "named_work", "cited_owned", "cited_site"]:
        line = [f"{metric:12}"]
        for by_q in waves:
            ids = sorted(by_q)
            point = summarise(by_q, metric, ids)
            boots = sorted(summarise(by_q, metric, rng.choices(ids, k=len(ids))) for _ in range(4000))
            n = sum(len(v) for v in by_q.values())
            k = sum(s[metric] for v in by_q.values() for s in v)
            line.append(f"{k}/{n} = {point:5.1%} (95% {boots[100]:.0%}-{boots[3899]:.0%})")
        print("   ".join(line))
    by_q = waves[-1]
    print("\nper question, last wave (named Adam / cited owned page / cited adamnoonan.xyz, of runs):")
    for i in sorted(by_q):
        v = by_q[i]
        print(f"  {i:12} {sum(s['named_adam'] for s in v)}/{len(v)}  {sum(s['cited_owned'] for s in v)}/{len(v)}  {sum(s['cited_site'] for s in v)}/{len(v)}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("ask"); a.add_argument("--out", required=True); a.add_argument("--runs", type=int, default=3)
    a.add_argument("--model", default="openai/gpt-5.6-luna"); a.add_argument("--cap", type=float, default=3.0)
    r = sub.add_parser("report"); r.add_argument("files", nargs="+")
    args = ap.parse_args()
    {"ask": ask, "report": report}[args.cmd](args)
