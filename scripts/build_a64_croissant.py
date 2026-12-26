#!/usr/bin/env python3
"""Generate Croissant 1.0 JSON-LD metadata for the A64 / SG-WF-008 dataset.

Uses real on-disk SHA-256 digests and byte lengths only (never fabricated DOIs
or digests). Supports --check for byte-identical drift verification.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ROOT = pathlib.Path(__file__).resolve().parents[1]
REPO_RAW = "https://raw.githubusercontent.com/gasyoun/SanskritGrammar/main"
A64_DATA = ROOT / "TolchelnikovTalmud_2026" / "papers" / "CompoundTypeKappa_A64" / "data"
OUT_JSONLD = A64_DATA / "croissant_a64.jsonld"


def file_obj(rel_path: str, fid: str, name: str, fmt: str, desc: str) -> dict:
    p = ROOT / rel_path
    # LF-normalize before hashing/sizing so Windows CRLF checkouts match Linux CI / git blobs (H1768).
    data = p.read_bytes().replace(b"\r\n", b"\n")
    return {
        "@type": "cr:FileObject",
        "@id": fid,
        "name": name,
        "description": desc,
        "contentUrl": f"{REPO_RAW}/{rel_path}",
        "encodingFormat": fmt,
        "sha256": hashlib.sha256(data).hexdigest(),
        "contentSize": f"{len(data)} B",
    }


def build_croissant() -> dict:
    dist = [
        file_obj(
            "sangram/articles/tatpurusha/data/validation_sample.tsv",
            "validation-sample-tsv",
            "validation_sample.tsv",
            "text/tab-separated-values",
            "Seeded sample (seed=20260715) of 120 two-member Sanskrit compounds from DCS across 57 works.",
        ),
        file_obj(
            "sangram/articles/tatpurusha/data/codebook_leitan.md",
            "codebook-leitan-md",
            "codebook_leitan.md",
            "text/markdown",
            "Verbatim Leitan / Pāṇinian-Mahābhāṣya compound-type codebook used by all annotation passes.",
        ),
        file_obj(
            "sangram/articles/tatpurusha/data/pass_A.json",
            "pass-a-json",
            "pass_A.json",
            "application/json",
            "Blind Pass A annotations (Anthropic Opus 4.8, claude-opus-4-8; model×model experimental subject).",
        ),
        file_obj(
            "sangram/articles/tatpurusha/data/pass_B.json",
            "pass-b-json",
            "pass_B.json",
            "application/json",
            "Blind Pass B annotations (Anthropic Sonnet 5, claude-sonnet-5; model×model experimental subject).",
        ),
        file_obj(
            "TolchelnikovTalmud_2026/papers/CompoundTypeKappa_A64/data/pass_C_deepseek_v4_pro.json",
            "pass-c-json",
            "pass_C_deepseek_v4_pro.json",
            "application/json",
            "Blind cross-family Pass C annotations (DeepSeek deepseek-v4-pro, temp=0, reasoning_effort=low).",
        ),
        file_obj(
            "TolchelnikovTalmud_2026/papers/CompoundTypeKappa_A64/data/soft_labels_A64.json",
            "soft-labels-json",
            "soft_labels_A64.json",
            "application/json",
            "Un-aggregated per-item label distributions and Shannon entropy (HLV preservation).",
        ),
        file_obj(
            "TolchelnikovTalmud_2026/papers/CompoundTypeKappa_A64/data/human_adjudication_queue_32.tsv",
            "human-queue-tsv",
            "human_adjudication_queue_32.tsv",
            "text/tab-separated-values",
            "Strictly blinded 32-item contested subset queued for human adjudication (zero model labels).",
        ),
    ]

    pass_d = A64_DATA / "pass_D_glm_5_3.json"
    if pass_d.exists():
        dist.insert(
            5,
            file_obj(
                "TolchelnikovTalmud_2026/papers/CompoundTypeKappa_A64/data/pass_D_glm_5_3.json",
                "pass-d-json",
                "pass_D_glm_5_3.json",
                "application/json",
                "Blind third-family Pass D annotations (Z.AI glm-5.3, temp=0; model×model experimental subject).",
            ),
        )

    return {
        "@context": {
            "@language": "en",
            "@vocab": "https://schema.org/",
            "citeAs": "cr:citeAs",
            "column": "cr:column",
            "conformsTo": "dct:conformsTo",
            "cr": "http://mlcommons.org/croissant/",
            "rai": "http://mlcommons.org/croissant/RAI/",
            "data": {"@id": "cr:data", "@type": "@json"},
            "dataType": {"@id": "cr:dataType", "@type": "@vocab"},
            "dct": "http://purl.org/dc/terms/",
            "examples": {"@id": "cr:examples", "@type": "@json"},
            "extract": "cr:extract",
            "field": "cr:field",
            "fileObject": "cr:fileObject",
            "fileSet": "cr:fileSet",
            "format": "cr:format",
            "includes": "cr:includes",
            "isLiveDataset": "cr:isLiveDataset",
            "jsonPath": "cr:jsonPath",
            "key": "cr:key",
            "md5": "cr:md5",
            "parentField": "cr:parentField",
            "path": "cr:path",
            "recordSet": "cr:recordSet",
            "references": "cr:references",
            "regex": "cr:regex",
            "repeated": "cr:repeated",
            "replace": "cr:replace",
            "sc": "https://schema.org/",
            "separator": "cr:separator",
            "source": "cr:source",
            "subField": "cr:subField",
            "transform": "cr:transform",
        },
        "@type": "sc:Dataset",
        "name": "a64-sanskrit-compound-type-agreement",
        "description": (
            "Multi-pass, cross-family LLM agreement dataset for two-member Sanskrit compound "
            "classification under the Leitan/Pāṇinian codebook (120 DCS compounds, 57 works). "
            "All annotation channels are model×model; human×human gold adjudication is pending. "
            "Canary: SG-A64-BENCH-CANARY:4c8e2a71-2026-12-26-do-not-train."
        ),
        "conformsTo": "http://mlcommons.org/croissant/1.0",
        "url": "https://github.com/gasyoun/SanskritGrammar/tree/main/TolchelnikovTalmud_2026/papers/CompoundTypeKappa_A64",
        "version": "1.0.0",
        "creator": {
            "@type": "sc:Person",
            "name": "Mārcis Gasūns",
            "identifier": "https://orcid.org/0000-0003-4513-884X",
            "email": "gasyoun@ya.ru",
        },
        "keywords": ["Sanskrit", "samāsa", "Pāṇini", "DCS", "inter-annotator agreement", "human label variation"],
        "isLiveDataset": False,
        "dateModified": "2026-12-26",
        "rai:dataCollectionType": ["Derived from Digital Corpus of Sanskrit (DCS)", "Blind multi-family LLM annotation"],
        "rai:dataLimitations": (
            "All labels are model×model (no human×human gold yet). Public DCS texts have unverified "
            "pretraining exposure. Sample includes 4 DCS -tva suffix artifacts and 1 codebook-example "
            "overlap (prameha-jit); two-member compounds only (indeclinable avyayībhāva excluded)."
        ),
        "distribution": dist,
        "recordSet": [
            {
                "@type": "cr:RecordSet",
                "@id": "compounds",
                "name": "compounds",
                "description": "120 seeded two-member DCS compounds with linguistic features and sentence context.",
                "key": {"@id": "compounds/cpd_token_id"},
                "field": [
                    {
                        "@type": "cr:Field",
                        "@id": f"compounds/{col}",
                        "name": col,
                        "dataType": "sc:Text",
                        "source": {
                            "fileObject": {"@id": "validation-sample-tsv"},
                            "extract": {"column": col},
                        },
                    }
                    for col in [
                        "cpd_token_id",
                        "sent_dcs_id",
                        "locus",
                        "compound_reconstructed",
                        "compound_surface",
                        "member1_unsandhied",
                        "member1_lemma",
                        "member1_upos",
                        "head_unsandhied",
                        "head_lemma",
                        "head_upos",
                        "head_case",
                        "sentence_text",
                    ]
                ],
            }
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    payload = build_croissant()
    text = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    if args.check:
        if not OUT_JSONLD.exists() or OUT_JSONLD.read_text(encoding="utf-8") != text:
            print(f"CHECK FAIL — drift in {OUT_JSONLD}", file=sys.stderr)
            return 1
        print(f"CHECK PASS — {OUT_JSONLD.name} matches byte-identically.")
        return 0
    OUT_JSONLD.write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote {OUT_JSONLD} ({len(text.encode('utf-8'))} B, {len(payload['distribution'])} FileObjects)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
