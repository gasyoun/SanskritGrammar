#!/usr/bin/env python3
"""H7248 Arm B runner — Qwen3.5-9B zero-shot / 3-shot morphological tagging.

Implements the protocol pre-registered in the H7248 report:
  * model qwen/qwen3.5-9b (OpenRouter), temperature 0, reasoning disabled;
  * prompt carries the FULL tag inventory (UPOS set + every FEATS key=Value pair,
    38 pairs — pinned training-side by scripts/h7248_armb_fewshot.py) and one
    worked example; the 3-shot arm adds the other three pinned training-side
    examples (never from the frozen sample);
  * output constrained to the CoNLL-U columns lemma / upos / feats, one JSON
    row per input token;
  * rows land in data/h7248/predictions/armB-<arm>.jsonl under the runner
    contract scored by scripts/h7248_tagging_bench.py (--predictions /
    --predictions-3shot);
  * inference cost (wall time, prompt/completion tokens, request/retry/parse
    counts) lands in data/h7248/predictions/armB-<arm>.cost.json.

Checkpoint/resume: completed sentences are appended immediately; a rerun skips
them. A killed run loses at most the sentences in flight.

Offline modes:
  --selftest   parse/normalisation unit checks, no network
  --dry-run    build and print the first two prompts, no network
Requires OPENROUTER_API_KEY in the environment (a funded key — the 29-11-2026
probe found this box's key pinned at a $0.00 monthly limit; see
data/h7248/armb_lane_probe_29-11-2026.json).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "h7248"
FEWSHOT = DATA / "armb_fewshot.json"
GOLD = DATA / "gold_sample.jsonl"
PRED_DIR = DATA / "predictions"
MODEL = "qwen/qwen3.5-9b"
API = "https://openrouter.ai/api/v1/chat/completions"
MAX_TOKENS = 1500
BACKOFF = [2, 8, 30, 60]

SYSTEM = (
    "You are a precise Sanskrit morphological tagger working in the Digital Corpus "
    "of Sanskrit (DCS) convention, IAST transliteration.\n"
    "For EVERY input token you must output exactly one JSON object with keys "
    "\"i\", \"lemma\", \"upos\", \"feats\" in the same order as the input:\n"
    "  - lemma: DCS lemma of the token (Latin/IAST letters, exact spelling).\n"
    "  - upos: one tag from the fixed inventory.\n"
    "  - feats: a pipe-separated list of key=Value pairs, each taken verbatim "
    "from the inventory below; use the empty string \"\" when the token carries "
    "no morphological features.\n"
    "Output ONLY the JSON array — no prose, no code fences.\n"
)

INVENTORY_TMPL = (
    "UPOS inventory ({n_upos} tags): {upos}\n"
    "FEATS key inventory ({n_keys} keys): {keys}\n"
    "FEATS pair inventory ({n_pairs} pairs, use verbatim): {pairs}\n"
)

WORKED_TMPL = (
    "Worked example. Input tokens:\n{inp}\n"
    "Correct output:\n{out}\n"
)

FEWSHOT_TMPL = (
    "Example {n} (stratum: {stratum}). Input tokens:\n{inp}\n"
    "Correct output:\n{out}\n"
)

TASK_TMPL = (
    "Tag this Sanskrit sentence. Input tokens:\n{inp}\n"
    "Output the JSON array now."
)


def load_fewshot() -> dict:
    return json.loads(FEWSHOT.read_text(encoding="utf-8"))


def load_gold_sentences() -> list[dict]:
    """manifest sentence order, tokens from the gold file (authoritative forms)."""
    by_sent: dict[str, list[dict]] = {}
    for line in GOLD.read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line)
            by_sent.setdefault(r["sent"], []).append(r)
    return [ {"id": k, "tokens": sorted(v, key=lambda r: r["i"])} for k, v in by_sent.items() ]


def tokens_json(tokens: list[dict]) -> str:
    return json.dumps([{"i": t["i"], "form": t["form"]} for t in tokens],
                      ensure_ascii=False)


def gold_out_json(tokens: list[dict]) -> str:
    return json.dumps([{"i": t["i"], "lemma": t["lemma"], "upos": t["upos"],
                        "feats": t["feats"]} for t in tokens], ensure_ascii=False)


def build_prompt(fs: dict, sent_tokens: list[dict], shots: int) -> list[dict]:
    inv = INVENTORY_TMPL.format(
        n_upos=len(fs["upos_inventory"]), upos=", ".join(fs["upos_inventory"]),
        n_keys=len(fs["feats_key_inventory"]), keys=", ".join(fs["feats_key_inventory"]),
        n_pairs=fs["feats_pair_inventory_size"],
        pairs=" | ".join(sorted(_pairs_from_inventory_note(fs))),
    )
    msgs = [{"role": "system", "content": SYSTEM + inv}]
    ex = fs["examples"]
    msgs.append({"role": "user", "content": WORKED_TMPL.format(
        inp=tokens_json(_as_i_rows(ex[0]["tokens"])), out=gold_out_json(_as_i_rows(ex[0]["tokens"])))})
    msgs.append({"role": "assistant", "content": gold_out_json(_as_i_rows(ex[0]["tokens"]))})
    for n, e in enumerate(ex[1:1 + max(0, shots - 1)], start=2):
        rows = _as_i_rows(e["tokens"])
        msgs.append({"role": "user", "content": FEWSHOT_TMPL.format(
            n=n, stratum=e["stratum"], inp=tokens_json(rows), out=gold_out_json(rows))})
        msgs.append({"role": "assistant", "content": gold_out_json(rows)})
    msgs.append({"role": "user", "content": TASK_TMPL.format(inp=tokens_json(sent_tokens))})
    return msgs


def _as_i_rows(tokens: list[dict]) -> list[dict]:
    return [{"i": i, "form": t["form"], "lemma": t["lemma"], "upos": t["upos"],
             "feats": t["feats"]} for i, t in enumerate(tokens)]


_PAIR_RE = re.compile(r"^[A-Za-z]+=[^|]+$")


def _pairs_from_inventory_note(fs: dict) -> list[str]:
    """Pair inventory: re-derivable from fewshot examples? No — the full pair set
    is bigger than the 4 examples. Derive it from the inventory sources is not
    stored per-pair; the runner therefore carries the pair list pinned in
    armb_fewshot.json under feats_pair_inventory (written by the pinning script)."""
    return fs.get("feats_pair_inventory", [])


ARRAY_RE = re.compile(r"\[.*\]", re.DOTALL)


def parse_output(content: str, n_tokens: int) -> tuple[list[dict], str]:
    """-> (rows, status). status: ok | empty | unparseable."""
    if not content or not content.strip():
        return [], "empty"
    m = ARRAY_RE.search(content)
    if not m:
        return [], "unparseable"
    try:
        arr = json.loads(m.group(0))
    except json.JSONDecodeError:
        return [], "unparseable"
    if not isinstance(arr, list):
        return [], "unparseable"
    rows = []
    for r in arr:
        if not isinstance(r, dict):
            continue
        i = r.get("i")
        if not isinstance(i, int) or not (0 <= i < n_tokens):
            continue
        rows.append({
            "i": i,
            "lemma": str(r.get("lemma", "")),
            "upos": str(r.get("upos", "")),
            "feats": str(r.get("feats", "")).replace("_", ""),
        })
    return rows, ("ok" if rows else "empty")


def call_api(msgs: list[dict], key: str) -> tuple[dict | None, str | None]:
    body = {
        "model": MODEL,
        "messages": msgs,
        "temperature": 0,
        "max_tokens": MAX_TOKENS,
        "reasoning": {"enabled": False},
    }
    req = urllib.request.Request(
        API, data=json.dumps(body).encode("utf-8"),
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json",
                 "User-Agent": "h7248-armb-runner"})
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            return json.load(resp), None
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:300]
        return None, f"HTTP {e.code}: {detail}"
    except Exception as e:  # noqa: BLE001 — runner logs and retries
        return None, f"{type(e).__name__}: {e}"


def run_arm(arm: str, shots: int, limit: int | None, workers: int, key: str) -> int:
    fs = load_fewshot()
    fs.setdefault("feats_pair_inventory", [])
    if not fs["feats_pair_inventory"]:
        print(f"FAIL: armb_fewshot.json carries no feats_pair_inventory list — "
              f"re-run scripts/h7248_armb_fewshot.py (updated) or pin pairs manually.")
        return 1
    sentences = load_gold_sentences()
    if limit:
        sentences = sentences[:limit]
    out_path = PRED_DIR / f"armB-{arm}.jsonl"
    cost_path = PRED_DIR / f"armB-{arm}.cost.json"
    PRED_DIR.mkdir(parents=True, exist_ok=True)

    done: set[str] = set()
    if out_path.exists():
        for line in out_path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                done.add(json.loads(line)["sent"])
    todo = [s for s in sentences if s["id"] not in done]
    print(f"arm={arm} shots={shots}: {len(sentences)} sentences, {len(done)} already done, "
          f"{len(todo)} to run")

    ledger = {"model": MODEL, "arm": arm, "shots": shots,
              "sentences_requested": len(sentences), "sentences_done": len(done),
              "parse_failures": 0, "api_failures": 0, "requests": 0, "retries": 0,
              "prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0,
              "wall_seconds": 0.0,
              "cost_note": "tokens as reported by the API usage field; wall time of the "
                           "run; USD cost not computed (no price snapshot pinned)"}

    def flush_cost():
        cost_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2,
                                        sort_keys=True) + "\n", encoding="utf-8", newline="\n")

    t0 = time.time()
    lock_write = __import__("threading").Lock()

    def one(sent: dict) -> None:
        msgs = build_prompt(fs, sent["tokens"], shots)
        for attempt in range(len(BACKOFF) + 1):
            with lock_write:
                ledger["requests"] += 1
                if attempt:
                    ledger["retries"] += 1
            d, err = call_api(msgs, key)
            if d is not None:
                ch = d["choices"][0]["message"] or {}
                content = ch.get("content")
                if content is None and ch.get("reasoning"):
                    content = ""  # reasoning-only answer counts as empty output
                rows, status = parse_output(content or "", len(sent["tokens"]))
                with lock_write:
                    u = d.get("usage") or {}
                    ledger["prompt_tokens"] += u.get("prompt_tokens", 0) or 0
                    ledger["completion_tokens"] += u.get("completion_tokens", 0) or 0
                    ledger["total_tokens"] += u.get("total_tokens", 0) or 0
                    if status != "ok":
                        ledger["parse_failures"] += 1
                    with out_path.open("a", encoding="utf-8", newline="\n") as fh:
                        for r in rows:
                            fh.write(json.dumps({"sent": sent["id"], **r},
                                                ensure_ascii=False) + "\n")
                    ledger["sentences_done"] += 1
                    ledger["wall_seconds"] = round(time.time() - t0, 1)
                    flush_cost()
                return
            if attempt == len(BACKOFF):
                with lock_write:
                    ledger["api_failures"] += 1
                    ledger["wall_seconds"] = round(time.time() - t0, 1)
                    flush_cost()
                print(f"  sent {sent['id']} failed after {attempt + 1} attempts: {err}")
                return
            time.sleep(BACKOFF[attempt])

    with ThreadPoolExecutor(max_workers=workers) as ex:
        list(ex.map(one, todo))
    with lock_write:
        ledger["wall_seconds"] = round(time.time() - t0, 1)
        flush_cost()
    print(json.dumps({k: ledger[k] for k in
                      ("sentences_done", "parse_failures", "api_failures",
                       "prompt_tokens", "completion_tokens", "wall_seconds")}, indent=2))
    return 0


def selftest() -> int:
    good = 'Here you go:\n[{"i":0,"lemma":"yad","upos":"PRON","feats":"Case=Nom|Gender=Masc|Number=Sing"},{"i":1,"lemma":"khalu","upos":"PART","feats":""}]'
    rows, st = parse_output(good, 2)
    assert st == "ok" and len(rows) == 2 and rows[0]["feats"].startswith("Case=Nom"), rows
    rows, st = parse_output('```json\n[{"i":0,"lemma":"tad","upos":"PRON","feats":"_"}]\n```', 1)
    assert st == "ok" and rows[0]["feats"] == "", rows  # "_" normalised to empty like gold
    rows, st = parse_output("", 3)
    assert st == "empty" and rows == []
    rows, st = parse_output("no json here", 3)
    assert st == "unparseable"
    rows, st = parse_output('[{"i":9,"lemma":"x","upos":"NOUN","feats":""}]', 1)
    assert rows == []  # out-of-range token index dropped
    fs = {"upos_inventory": ["NOUN"], "feats_key_inventory": ["Case"],
          "feats_pair_inventory": ["Case=Nom"], "feats_pair_inventory_size": 1,
          "examples": [{"stratum": "s", "tokens": [{"form": "f", "lemma": "l",
                       "upos": "NOUN", "feats": "Case=Nom"}]}]}
    msgs = build_prompt(fs, [{"i": 0, "form": "g"}], shots=1)
    assert msgs[0]["role"] == "system" and "Case=Nom" in msgs[0]["content"]
    assert msgs[-1]["role"] == "user" and '"i": 0' in msgs[-1]["content"].replace("'i': 0", '"i": 0')
    assert len(msgs) == 4  # system, worked u/a, task
    msgs3 = build_prompt(fs, [{"i": 0, "form": "g"}], shots=3)
    assert len(msgs3) == 4  # only one example pinned: 3-shot == zero-shot inventory here
    print("PASS selftest: parse/normalise/prompt-build")
    return 0


def dry_run(shots: int, limit: int) -> int:
    fs = load_fewshot()
    fs.setdefault("feats_pair_inventory", [])
    sentences = load_gold_sentences()[:limit]
    for s in sentences:
        msgs = build_prompt(fs, s["tokens"], shots)
        print(f"=== sent {s['id']} shots={shots} messages={len(msgs)} ===")
        for m in msgs:
            print(f"--- {m['role']} ---")
            print(m["content"][:600])
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", choices=["zeroshot", "3shot", "both"], default="both")
    ap.add_argument("--limit", type=int, default=None,
                    help="deterministic prefix of the manifest order (smoke runs)")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if args.selftest:
        return selftest()
    key = os.environ.get("OPENROUTER_API_KEY", "")
    if not key and not args.dry_run:
        print("FAIL: OPENROUTER_API_KEY not set — Arm B cannot run on this box; "
              "see data/h7248/armb_lane_probe_29-11-2026.json for the pinned probe.")
        return 1
    if args.dry_run:
        return dry_run(shots=1, limit=2)

    arms = [("zeroshot", 1)] if args.arm == "zeroshot" else \
           [("3shot", 3)] if args.arm == "3shot" else [("zeroshot", 1), ("3shot", 3)]
    for arm, shots in arms:
        rc = run_arm(arm, shots, args.limit, args.workers, key)
        if rc:
            return rc
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
