#!/usr/bin/env python3
"""Run blind cross-family Pass C annotation on the frozen A64/SG-WF-008 sample.

Reads ONLY:
  - sangram/articles/tatpurusha/data/codebook_leitan.md (verbatim)
  - sangram/articles/tatpurusha/data/validation_sample.tsv (120 items)

Never reads pass_A.json, pass_B.json, validation_verdicts.tsv, or
annotations_full.tsv — Pass C is strictly blind to prior LLM passes.

API key is read in-process from DEEPSEEK_API_KEY env var or
~/.local/share/opencode/auth.json ("deepseek.key"). Secrets are never logged,
printed, or persisted.

Outputs (under TolchelnikovTalmud_2026/papers/CompoundTypeKappa_A64/data/):
  - pass_C_deepseek_v4_pro.json
  - pass_C_manifest.json
"""

from __future__ import annotations

import argparse
import concurrent.futures
import csv
import datetime as dt
import hashlib
import json
import os
import pathlib
import sys
import threading
import time
import urllib.error
import urllib.request

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ROOT = pathlib.Path(__file__).resolve().parents[1]
CODEBOOK_PATH = ROOT / "sangram" / "articles" / "tatpurusha" / "data" / "codebook_leitan.md"
SAMPLE_PATH = ROOT / "sangram" / "articles" / "tatpurusha" / "data" / "validation_sample.tsv"
OUT_DIR = ROOT / "TolchelnikovTalmud_2026" / "papers" / "CompoundTypeKappa_A64" / "data"
OUT_JSON = OUT_DIR / "pass_C_deepseek_v4_pro.json"
OUT_MANIFEST = OUT_DIR / "pass_C_manifest.json"
CHECKPOINT_JSONL = OUT_DIR / ".pass_C_checkpoint.jsonl"

ENDPOINT = "https://api.deepseek.com/v1/chat/completions"
DEFAULT_MODEL = "deepseek-v4-pro"
CANARY = "SG-A64-PASSC-CANARY:9f3c7d12-2026-12-26-do-not-train"

VALID_COARSE = {
    "tatpurusa",
    "bahuvrihi",
    "dvandva",
    "avyayibhava",
    "kevala-samasa",
    "unclear",
}
VALID_FINE = {
    "tat-dvitiya",
    "tat-trtiya",
    "tat-caturthi",
    "tat-pancami",
    "tat-sasthi",
    "tat-saptami",
    "karmadharaya",
    "dvigu",
    "nan",
    "pradi",
    "gati",
    "upapada",
    "tat-other",
}

FORMAT_ADDENDUM = """

## Strict Machine-Readable Output Schema (ASCII Labels)

Return ONLY a single valid JSON object (no markdown fences, no extra prose) with these exact keys:
- "cpd_token_id": string (copied verbatim from the input item)
- "coarse": one of ["tatpurusa", "bahuvrihi", "dvandva", "avyayibhava", "kevala-samasa", "unclear"]
- "fine": if and only if coarse == "tatpurusa", one of ["tat-dvitiya", "tat-trtiya", "tat-caturthi", "tat-pancami", "tat-sasthi", "tat-saptami", "karmadharaya", "dvigu", "nan", "pradi", "gati", "upapada", "tat-other"]; otherwise exactly "n/a"
- "vigraha": short IAST vigraha paraphrase
- "rationale": concise one-sentence rationale in English citing the relation of member1 to head
- "confidence": number in [0.0, 1.0] representing your calibrated probability that your (coarse, fine) classification is the standard Pāṇinian/Leitan label

Use plain ASCII labels WITHOUT diacritics for "coarse" and "fine" exactly as listed above (e.g., "tatpurusa", "tat-sasthi", "karmadharaya", "nan").
"""


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: pathlib.Path) -> str:
    return sha256_bytes(p.read_bytes())


def load_api_key() -> str:
    env_key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    if env_key:
        return env_key
    auth_path = pathlib.Path.home() / ".local" / "share" / "opencode" / "auth.json"
    if auth_path.exists():
        data = json.loads(auth_path.read_text(encoding="utf-8"))
        key = str(data.get("deepseek", {}).get("key", "")).strip()
        if key:
            return key
    raise RuntimeError("No DeepSeek API key found in DEEPSEEK_API_KEY or opencode auth.json")


def build_user_prompt(row: dict[str, str]) -> str:
    fields = [
        "cpd_token_id",
        "locus",
        "compound_reconstructed",
        "compound_surface",
        "member1_unsandhied",
        "member1_lemma",
        "member1_upos",
        "member1_dict_grammar",
        "head_unsandhied",
        "head_lemma",
        "head_upos",
        "head_case",
        "head_gender",
        "head_number",
        "head_dict_grammar",
        "sentence_text",
    ]
    lines = ["Classify this single 2-member Sanskrit compound according to the codebook:"]
    for k in fields:
        lines.append(f"{k}: {row.get(k, '')}")
    return "\n".join(lines)


def validate_record(obj: dict, expected_id: str) -> dict:
    coarse = str(obj.get("coarse", "")).strip()
    fine = str(obj.get("fine", "")).strip()
    if coarse not in VALID_COARSE:
        raise ValueError(f"Invalid coarse label {coarse!r} for {expected_id}")
    if coarse == "tatpurusa":
        if fine not in VALID_FINE:
            raise ValueError(f"Invalid fine label {fine!r} for tatpurusa item {expected_id}")
    else:
        if fine != "n/a":
            raise ValueError(f"Non-tatpurusa item {expected_id} must have fine='n/a', got {fine!r}")
    conf = obj.get("confidence", None)
    if conf is None or not isinstance(conf, (int, float)) or not (0.0 <= float(conf) <= 1.0):
        raise ValueError(f"Invalid confidence {conf!r} for {expected_id}")
    vigraha = str(obj.get("vigraha", "")).strip()
    rationale = str(obj.get("rationale", "")).strip()
    return {
        "cpd_token_id": expected_id,
        "coarse": coarse,
        "fine": fine,
        "vigraha": vigraha,
        "rationale": rationale,
        "confidence": round(float(conf), 4),
    }


def parse_json_content(text: str) -> dict:
    s = text.strip()
    if s.startswith("```"):
        lines = s.splitlines()
        if lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        s = "\n".join(lines).strip()
    return json.loads(s)


def classify_one(
    row: dict[str, str],
    system_prompt: str,
    api_key: str,
    model: str,
    max_retries: int = 4,
) -> tuple[dict, str, dict, int]:
    item_id = str(row["cpd_token_id"])
    user_prompt = build_user_prompt(row)
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0,
        "max_tokens": 4096,
        "reasoning_effort": "low",
        "response_format": {"type": "json_object"},
    }
    raw_body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    last_err: Exception | None = None
    for attempt in range(1, max_retries + 1):
        try:
            req = urllib.request.Request(
                ENDPOINT,
                data=raw_body,
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                    "User-Agent": "SanskritGrammar-A64-PassC/1.0",
                },
            )
            with urllib.request.urlopen(req, timeout=90) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            served = str(data.get("model", ""))
            choice = data["choices"][0]
            content = choice["message"].get("content", "") or ""
            usage = data.get("usage", {})
            if not content.strip():
                r_tok = (usage.get("completion_tokens_details") or {}).get("reasoning_tokens", "?")
                raise ValueError(f"Empty content (finish_reason={choice.get('finish_reason')}, reasoning_tokens={r_tok})")
            parsed = parse_json_content(content)
            rec = validate_record(parsed, item_id)
            rec["served_model"] = served
            return rec, served, usage, attempt - 1
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, ValueError, KeyError, json.JSONDecodeError) as e:
            last_err = e
            print(f"RETRY item={item_id} attempt={attempt}/{max_retries} err={type(e).__name__}: {str(e)[:120]}", file=sys.stderr, flush=True)
            wait = min(2 ** attempt, 12)
            time.sleep(wait)
    raise RuntimeError(f"Failed item {item_id} after {max_retries} attempts: {last_err}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--limit", type=int, default=0, help="Optional cap for smoke testing (0 = all 120)")
    args = parser.parse_args()

    codebook_text = CODEBOOK_PATH.read_text(encoding="utf-8")
    system_prompt = codebook_text + FORMAT_ADDENDUM
    with SAMPLE_PATH.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    if args.limit > 0:
        rows = rows[: args.limit]

    prompt_sha = sha256_bytes(system_prompt.encode("utf-8"))
    codebook_sha = sha256_file(CODEBOOK_PATH)
    sample_sha = sha256_file(SAMPLE_PATH)
    script_sha = sha256_file(pathlib.Path(__file__).resolve())

    if args.dry_run:
        print(f"DRY RUN — items={len(rows)} model={args.model} workers={args.workers}")
        print(f"codebook_sha256={codebook_sha}")
        print(f"sample_sha256={sample_sha}")
        print(f"system_prompt_sha256={prompt_sha}")
        print(f"script_sha256={script_sha}")
        print("sample prompt (item 0):")
        print(build_user_prompt(rows[0])[:600])
        return 0

    api_key = load_api_key()
    t0 = time.time()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    results_by_id: dict[str, dict] = {}
    served_counts: dict[str, int] = {}
    total_prompt = 0
    total_completion = 0
    total_reasoning = 0
    total_cached = 0
    total_retries = 0
    ckpt_lock = threading.Lock()

    if CHECKPOINT_JSONL.exists():
        for line in CHECKPOINT_JSONL.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            entry = json.loads(line)
            rec = entry["rec"]
            cid = rec["cpd_token_id"]
            if cid not in results_by_id:
                results_by_id[cid] = rec
                served = entry.get("served", rec.get("served_model", ""))
                served_counts[served] = served_counts.get(served, 0) + 1
                u = entry.get("usage", {})
                total_prompt += int(u.get("prompt_tokens", 0) or 0)
                total_completion += int(u.get("completion_tokens", 0) or 0)
                total_reasoning += int((u.get("completion_tokens_details") or {}).get("reasoning_tokens", 0) or 0)
                total_cached += int((u.get("prompt_tokens_details") or {}).get("cached_tokens", 0) or 0)
                total_retries += int(entry.get("retries", 0) or 0)
        print(f"Resumed {len(results_by_id)} items from checkpoint.", flush=True)

    pending_rows = [r for r in rows if str(r["cpd_token_id"]) not in results_by_id]
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        fut_map = {
            ex.submit(classify_one, row, system_prompt, api_key, args.model): str(row["cpd_token_id"])
            for row in pending_rows
        }
        done = len(results_by_id)
        for fut in concurrent.futures.as_completed(fut_map):
            rec, served, usage, retries = fut.result()
            with ckpt_lock, CHECKPOINT_JSONL.open("a", encoding="utf-8") as cf:
                cf.write(json.dumps({"rec": rec, "served": served, "usage": usage, "retries": retries}, ensure_ascii=False) + "\n")
            results_by_id[rec["cpd_token_id"]] = rec
            served_counts[served] = served_counts.get(served, 0) + 1
            total_prompt += int(usage.get("prompt_tokens", 0) or 0)
            total_completion += int(usage.get("completion_tokens", 0) or 0)
            comp_details = usage.get("completion_tokens_details") or {}
            total_reasoning += int(comp_details.get("reasoning_tokens", 0) or 0)
            prompt_details = usage.get("prompt_tokens_details") or {}
            total_cached += int(prompt_details.get("cached_tokens", 0) or 0)
            total_retries += retries
            done += 1
            if done % 10 == 0 or done == len(rows):
                print(f"[{done}/{len(rows)}] elapsed={time.time()-t0:.1f}s retries={total_retries}", flush=True)

    # Preserve exact input ordering from validation_sample.tsv
    ordered = [results_by_id[str(r["cpd_token_id"])] for r in rows]

    out_bytes = (json.dumps(ordered, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    OUT_JSON.write_bytes(out_bytes)
    if CHECKPOINT_JSONL.exists() and args.limit == 0:
        CHECKPOINT_JSONL.unlink()

    manifest = {
        "canary": CANARY,
        "run_timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "pass_name": "Pass C (blind cross-family)",
        "provider_family": "DeepSeek",
        "requested_model": args.model,
        "served_models": served_counts,
        "endpoint": ENDPOINT,
        "decoding": {
            "temperature": 0,
            "max_tokens": 4096,
            "reasoning_effort": "low",
            "response_format": "json_object",
        },
        "isolation": "One independent API request per compound; Pass A/B labels, verdicts, and prior rationales never read or supplied.",
        "n_items": len(ordered),
        "n_retries": total_retries,
        "elapsed_seconds": round(time.time() - t0, 2),
        "usage": {
            "prompt_tokens": total_prompt,
            "completion_tokens": total_completion,
            "reasoning_tokens": total_reasoning,
            "cached_prompt_tokens": total_cached,
        },
        "inputs": {
            "codebook_path": "sangram/articles/tatpurusha/data/codebook_leitan.md",
            "codebook_sha256": codebook_sha,
            "sample_path": "sangram/articles/tatpurusha/data/validation_sample.tsv",
            "sample_sha256": sample_sha,
            "system_prompt_sha256": prompt_sha,
            "format_addendum": FORMAT_ADDENDUM.strip(),
            "script_path": "scripts/run_a64_pass_c.py",
            "script_sha256": script_sha,
        },
        "output": {
            "path": "TolchelnikovTalmud_2026/papers/CompoundTypeKappa_A64/data/pass_C_deepseek_v4_pro.json",
            "sha256": sha256_bytes(out_bytes),
        },
    }
    OUT_MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(ordered)} items to {OUT_JSON}")
    print(f"Output SHA-256: {manifest['output']['sha256']}")
    print(f"Served models: {served_counts}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
