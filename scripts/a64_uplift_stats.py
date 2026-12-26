"""Pure statistical primitives and audit helpers for A64 ACL-uplift evaluation."""

from __future__ import annotations

import hashlib
import math
import pathlib
import random
import unicodedata
from collections import Counter, defaultdict

THRESHOLD = 0.70
UPLIFT_N_BOOT = 5000

Z_95_TWO = 1.959963984540054
Z_95_ONE = 1.6448536269514722
Z_80_ONE = 0.8416212335729143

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

def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def norm_cdf(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def wilson_ci95(k: int, n: int) -> tuple[float, float]:
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    z = Z_95_TWO
    z2 = z * z
    denom = 1.0 + z2 / n
    center = (p + z2 / (2.0 * n)) / denom
    half = z * math.sqrt((p * (1.0 - p) + z2 / (4.0 * n)) / n) / denom
    return (round(max(0.0, center - half), 4), round(min(1.0, center + half), 4))


def cohen_kappa(pairs: list[tuple[str, str]]) -> float | None:
    n = len(pairs)
    if n == 0:
        return None
    agree = sum(1 for a, b in pairs if a == b)
    p_o = agree / n
    ca = Counter(a for a, _ in pairs)
    cb = Counter(b for _, b in pairs)
    cats = set(ca) | set(cb)
    p_e = sum((ca.get(k, 0) / n) * (cb.get(k, 0) / n) for k in cats)
    if p_e == 1.0:
        return 1.0
    return (p_o - p_e) / (1.0 - p_e)


def brennan_prediger_kappa(pairs: list[tuple[str, str]], num_cats: int) -> float | None:
    n = len(pairs)
    if n == 0 or num_cats < 2:
        return None
    p_o = sum(1 for a, b in pairs if a == b) / n
    return (num_cats * p_o - 1.0) / (num_cats - 1.0)


def gwets_ac1(pairs: list[tuple[str, str]]) -> float | None:
    n = len(pairs)
    if n == 0:
        return None
    p_o = sum(1 for a, b in pairs if a == b) / n
    ca = Counter(a for a, _ in pairs)
    cb = Counter(b for _, b in pairs)
    cats = set(ca) | set(cb)
    q = len(cats)
    if q < 2:
        return 1.0
    p_e = sum(((ca.get(k, 0) + cb.get(k, 0)) / (2.0 * n)) * (1.0 - (ca.get(k, 0) + cb.get(k, 0)) / (2.0 * n)) for k in cats) / (q - 1)
    if p_e >= 1.0:
        return 0.0
    return (p_o - p_e) / (1.0 - p_e)


def fleiss_kappa(units: list[list[str]]) -> float | None:
    """Fleiss' kappa for equal number of raters m >= 2 per unit."""
    if not units:
        return None
    m = len(units[0])
    if m < 2 or any(len(u) != m for u in units):
        raise ValueError("Fleiss kappa requires equal rater counts m >= 2")
    n = len(units)
    total_counts: Counter[str] = Counter()
    p_i_sum = 0.0
    for u in units:
        c = Counter(u)
        total_counts.update(c)
        p_i_sum += (sum(v * v for v in c.values()) - m) / (m * (m - 1))
    p_bar = p_i_sum / n
    total = n * m
    p_e = sum((v / total) ** 2 for v in total_counts.values())
    if p_e >= 1.0:
        return 1.0
    return (p_bar - p_e) / (1.0 - p_e)


def krippendorff_alpha_nominal(units: list[list[str]]) -> float | None:
    """Exact nominal Krippendorff's alpha via coincidence matrix."""
    coinc: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(float))
    total_pairable = 0.0
    for u in units:
        m_u = len(u)
        if m_u < 2:
            continue
        total_pairable += m_u
        w = 1.0 / (m_u - 1)
        for i in range(m_u):
            for j in range(m_u):
                if i == j:
                    continue
                coinc[u[i]][u[j]] += w
    if total_pairable <= 1.0:
        return None
    cats = sorted(coinc.keys())
    n_c = {c: sum(coinc[c].values()) for c in cats}
    d_o = sum(coinc[c][k] for c in cats for k in cats if c != k) / total_pairable
    d_e = sum(n_c[c] * n_c[k] for c in cats for k in cats if c != k) / (total_pairable * (total_pairable - 1.0))
    if d_e == 0.0:
        return 1.0
    return 1.0 - (d_o / d_e)


def jensen_shannon_divergence(dist_a: dict[str, int], dist_b: dict[str, int]) -> float:
    """Normalized JSD (log base 2, in [0, 1]) between two categorical count dicts."""
    na = sum(dist_a.values())
    nb = sum(dist_b.values())
    if na == 0 or nb == 0:
        return 0.0
    cats = set(dist_a) | set(dist_b)
    jsd = 0.0
    for c in cats:
        p = dist_a.get(c, 0) / na
        q = dist_b.get(c, 0) / nb
        m = 0.5 * (p + q)
        if p > 0.0:
            jsd += 0.5 * p * math.log2(p / m)
        if q > 0.0:
            jsd += 0.5 * q * math.log2(q / m)
    return max(0.0, min(1.0, jsd))


def shannon_entropy_bits(labels: list[str]) -> float:
    n = len(labels)
    if n == 0:
        return 0.0
    counts = Counter(labels)
    return -sum((v / n) * math.log2(v / n) for v in counts.values() if v > 0)


def percentile_ci_and_se(values: list[float]) -> tuple[list[float], float]:
    vals = sorted(values)
    n = len(vals)
    lo = vals[int(0.025 * n)]
    hi = vals[int(0.975 * n) - 1]
    mean = sum(vals) / n
    var = sum((x - mean) ** 2 for x in vals) / max(1, n - 1)
    return ([round(lo, 4), round(hi, 4)], round(math.sqrt(var), 4))


def bootstrap_stat(items: list, stat_fn, rng: random.Random, n_boot: int = UPLIFT_N_BOOT) -> tuple[list[float], float]:
    m = len(items)
    vals = []
    for _ in range(n_boot):
        sample = [items[rng.randrange(m)] for _ in range(m)]
        v = stat_fn(sample)
        if v is not None:
            vals.append(v)
    return percentile_ci_and_se(vals)


def cluster_bootstrap_stat(
    clusters: list[list],
    stat_fn,
    rng: random.Random,
    n_boot: int = UPLIFT_N_BOOT,
) -> tuple[list[float], float]:
    w = len(clusters)
    vals = []
    for _ in range(n_boot):
        sample = []
        for _ in range(w):
            sample.extend(clusters[rng.randrange(w)])
        v = stat_fn(sample)
        if v is not None:
            vals.append(v)
    return percentile_ci_and_se(vals)


def gate_band(point: float, ci_lo: float, threshold: float = THRESHOLD) -> str:
    if point < threshold:
        return "FAIL"
    if ci_lo < threshold:
        return "BOUNDARY_DEMOTE"
    return "CLEAR"


def power_and_mde(kappa_hat: float, se_item: float, se_cluster: float, n: int, threshold: float = THRESHOLD) -> dict:
    mde_1s = (Z_95_ONE + Z_80_ONE) * se_item
    mde_2s = (Z_95_TWO + Z_80_ONE) * se_item
    mde_1s_cl = (Z_95_ONE + Z_80_ONE) * se_cluster
    pwr_1s = norm_cdf((kappa_hat - threshold) / se_item - Z_95_ONE) if se_item > 0 else 1.0
    pwr_1s_cl = norm_cdf((kappa_hat - threshold) / se_cluster - Z_95_ONE) if se_cluster > 0 else 1.0
    delta = kappa_hat - threshold
    if delta > 0 and se_item > 0:
        n_req = math.ceil(n * ((Z_95_ONE + Z_80_ONE) * se_item / delta) ** 2)
    else:
        n_req = None
    return {
        "n": n,
        "threshold": threshold,
        "mde_1sided_a05_p80_item": round(mde_1s, 4),
        "mde_2sided_a05_p80_item": round(mde_2s, 4),
        "mde_1sided_a05_p80_work_clustered": round(mde_1s_cl, 4),
        "power_1sided_vs_070_item": round(pwr_1s, 4),
        "power_1sided_vs_070_work_clustered": round(pwr_1s_cl, 4),
        "approx_n_for_80pct_power_at_observed_kappa": n_req,
    }


def extract_work(locus: str) -> str:
    return unicodedata.normalize("NFC", locus.split()[0].strip()) if locus.strip() else "UNKNOWN"


def scorer_audit(passes: dict[str, dict[str, dict]], sample_ids: list[str]) -> dict:
    report: dict = {"passes": {}, "all_clean": True}
    for pname, pmap in passes.items():
        ids = set(pmap.keys())
        missing = sorted(set(sample_ids) - ids)
        extra = sorted(ids - set(sample_ids))
        bad_coarse = []
        bad_fine = []
        inv_errors = []
        non_ascii_labels = []
        for i, rec in pmap.items():
            c = rec["coarse"]
            f = rec.get("fine", "n/a")
            if c not in VALID_COARSE:
                bad_coarse.append((i, c))
            if not c.isascii() or not f.isascii():
                non_ascii_labels.append((i, c, f))
            if c == "tatpurusa":
                if f not in VALID_FINE:
                    bad_fine.append((i, f))
            else:
                if f != "n/a":
                    inv_errors.append((i, c, f))
        ok = not (missing or extra or bad_coarse or bad_fine or inv_errors or non_ascii_labels)
        if not ok:
            report["all_clean"] = False
        report["passes"][pname] = {
            "n_items": len(pmap),
            "missing_ids": missing,
            "extra_ids": extra,
            "invalid_coarse": bad_coarse,
            "invalid_fine": bad_fine,
            "coarse_fine_invariant_errors": inv_errors,
            "non_ascii_labels": non_ascii_labels,
            "coarse_label_set": sorted({r["coarse"] for r in pmap.values()}),
            "fine_label_set": sorted({r.get("fine", "n/a") for r in pmap.values()}),
            "clean": ok,
        }
    return report


def pairwise_stats(
    ids: list[str],
    map_x: dict[str, dict],
    map_y: dict[str, dict],
    work_by_id: dict[str, str],
    tier: str,
    num_codebook_cats: int,
    rng: random.Random,
    n_boot: int = UPLIFT_N_BOOT,
) -> dict:
    key = "coarse" if tier == "coarse" else "fine"
    pairs = [(map_x[i][key], map_y[i][key]) for i in ids]
    n = len(pairs)
    agree = sum(1 for a, b in pairs if a == b)
    p_o = agree / n if n else 0.0
    wilson = wilson_ci95(agree, n)
    ca = Counter(a for a, _ in pairs)
    cb = Counter(b for _, b in pairs)
    maj_a = ca.most_common(1)[0] if ca else ("", 0)
    maj_b = cb.most_common(1)[0] if cb else ("", 0)
    k = cohen_kappa(pairs) or 0.0
    alpha = krippendorff_alpha_nominal([[a, b] for a, b in pairs]) or 0.0
    ac1 = gwets_ac1(pairs) or 0.0
    bp = brennan_prediger_kappa(pairs, num_codebook_cats) or 0.0
    pabak_binary = 2.0 * p_o - 1.0
    jsd = jensen_shannon_divergence(dict(ca), dict(cb))

    ci_k, se_k = bootstrap_stat(pairs, cohen_kappa, rng, n_boot)
    ci_a, se_a = bootstrap_stat([[a, b] for a, b in pairs], krippendorff_alpha_nominal, rng, n_boot)

    by_work: dict[str, list[tuple[str, str]]] = defaultdict(list)
    for i, p in zip(ids, pairs):
        by_work[work_by_id[i]].append(p)
    clusters = list(by_work.values())
    ci_k_cl, se_k_cl = cluster_bootstrap_stat(clusters, cohen_kappa, rng, n_boot)

    cats = sorted(set(ca) | set(cb))
    confusion = {a: {b: 0 for b in cats} for a in cats}
    for a, b in pairs:
        confusion[a][b] += 1

    disagreements = Counter(tuple(sorted([a, b])) for a, b in pairs if a != b)

    return {
        "n": n,
        "n_works": len(clusters),
        "agree": agree,
        "observed_agreement": round(p_o, 4),
        "observed_agreement_wilson_ci95": list(wilson),
        "majority_class_x": {"label": maj_a[0], "count": maj_a[1], "share": round(maj_a[1] / n, 4) if n else 0.0},
        "majority_class_y": {"label": maj_b[0], "count": maj_b[1], "share": round(maj_b[1] / n, 4) if n else 0.0},
        "cohen_kappa": round(k, 4),
        "cohen_kappa_ci95_item": ci_k,
        "cohen_kappa_se_item": se_k,
        "cohen_kappa_ci95_work_clustered": ci_k_cl,
        "cohen_kappa_se_work_clustered": se_k_cl,
        "krippendorff_alpha": round(alpha, 4),
        "krippendorff_alpha_ci95_item": ci_a,
        "krippendorff_alpha_se_item": se_a,
        "gwets_ac1": round(ac1, 4),
        "brennan_prediger_kappa": round(bp, 4),
        "brennan_prediger_K": num_codebook_cats,
        "pabak_binary_formula_ref": round(pabak_binary, 4),
        "marginal_jsd_bits": round(jsd, 6),
        "gate_band_item_ci": gate_band(k, ci_k[0]),
        "gate_band_work_clustered_ci": gate_band(k, ci_k_cl[0]),
        "power_mde": power_and_mde(k, se_k, se_k_cl, n),
        "confusion_pairs_undirected": {f"{a}<->{b}": cnt for (a, b), cnt in disagreements.most_common()},
        "dist_x": dict(ca),
        "dist_y": dict(cb),
        "confusion": confusion,
    }


def three_way_stats(
    ids: list[str],
    maps: list[dict[str, dict]],
    work_by_id: dict[str, str],
    tier: str,
    rng: random.Random,
    n_boot: int = UPLIFT_N_BOOT,
) -> dict:
    key = "coarse" if tier == "coarse" else "fine"
    units = [[m[i][key] for m in maps] for i in ids]
    n = len(units)
    fk = fleiss_kappa(units) or 0.0
    ka = krippendorff_alpha_nominal(units) or 0.0
    ci_fk, se_fk = bootstrap_stat(units, fleiss_kappa, rng, n_boot)
    ci_ka, se_ka = bootstrap_stat(units, krippendorff_alpha_nominal, rng, n_boot)

    by_work: dict[str, list[list[str]]] = defaultdict(list)
    for i, u in zip(ids, units):
        by_work[work_by_id[i]].append(u)
    clusters = list(by_work.values())
    ci_fk_cl, se_fk_cl = cluster_bootstrap_stat(clusters, fleiss_kappa, rng, n_boot)
    ci_ka_cl, se_ka_cl = cluster_bootstrap_stat(clusters, krippendorff_alpha_nominal, rng, n_boot)

    unanimous = sum(1 for u in units if len(set(u)) == 1)
    majority = sum(1 for u in units if Counter(u).most_common(1)[0][1] >= 2)
    split_3 = sum(1 for u in units if len(set(u)) == 3)
    entropies = [shannon_entropy_bits(u) for u in units]

    return {
        "n": n,
        "n_works": len(clusters),
        "fleiss_kappa": round(fk, 4),
        "fleiss_kappa_ci95_item": ci_fk,
        "fleiss_kappa_se_item": se_fk,
        "fleiss_kappa_ci95_work_clustered": ci_fk_cl,
        "fleiss_kappa_se_work_clustered": se_fk_cl,
        "krippendorff_alpha": round(ka, 4),
        "krippendorff_alpha_ci95_item": ci_ka,
        "krippendorff_alpha_se_item": se_ka,
        "krippendorff_alpha_ci95_work_clustered": ci_ka_cl,
        "krippendorff_alpha_se_work_clustered": se_ka_cl,
        "unanimous_3_of_3": unanimous,
        "unanimous_rate": round(unanimous / n, 4) if n else 0.0,
        "unanimous_wilson_ci95": list(wilson_ci95(unanimous, n)),
        "majority_at_least_2_of_3": majority,
        "majority_rate": round(majority / n, 4) if n else 0.0,
        "all_three_distinct": split_3,
        "mean_item_entropy_bits": round(sum(entropies) / n, 4) if n else 0.0,
        "max_possible_entropy_3_coders_bits": round(math.log2(3), 4),
        "gate_band_item_ci_alpha": gate_band(ka, ci_ka[0]),
        "gate_band_work_clustered_ci_alpha": gate_band(ka, ci_ka_cl[0]),
        "power_mde_alpha": power_and_mde(ka, se_ka, se_ka_cl, n),
    }


def calibration_diagnostic(
    ids: list[str],
    map_a: dict[str, dict],
    map_b: dict[str, dict],
    map_c: dict[str, dict],
) -> dict:
    """ECE and abstention curve for Pass C self-reported confidence vs A&B consensus.

    Strictly labeled as model×model agreement proxy (NOT human gold accuracy).
    """
    rows = []
    for i in ids:
        if map_a[i]["coarse"] == map_b[i]["coarse"] and map_a[i]["fine"] == map_b[i]["fine"]:
            conf = float(map_c[i]["confidence"])
            match_coarse = int(map_c[i]["coarse"] == map_a[i]["coarse"])
            match_exact = int(match_coarse and map_c[i]["fine"] == map_a[i]["fine"])
            rows.append((conf, match_coarse, match_exact))
    n = len(rows)
    if n == 0:
        return {"n_ab_consensus": 0}

    def ece_10bin(target_idx: int) -> tuple[float, list[dict]]:
        bins = []
        ece = 0.0
        for b in range(10):
            lo = b / 10.0
            hi = (b + 1) / 10.0
            subset = [r for r in rows if (lo <= r[0] < hi) or (b == 9 and r[0] == 1.0)]
            if not subset:
                continue
            avg_conf = sum(r[0] for r in subset) / len(subset)
            avg_acc = sum(r[target_idx] for r in subset) / len(subset)
            ece += (len(subset) / n) * abs(avg_acc - avg_conf)
            bins.append({
                "bin": f"[{lo:.1f},{hi:.1f}]",
                "n": len(subset),
                "mean_conf": round(avg_conf, 4),
                "agreement_rate": round(avg_acc, 4),
            })
        return round(ece, 4), bins

    ece_c, bins_c = ece_10bin(1)
    ece_e, bins_e = ece_10bin(2)

    curve = []
    for thr in [0.0, 0.5, 0.7, 0.8, 0.9, 0.95]:
        sub = [r for r in rows if r[0] >= thr]
        m = len(sub)
        curve.append({
            "min_conf": thr,
            "coverage_n": m,
            "coverage_rate": round(m / n, 4),
            "coarse_agreement": round(sum(r[1] for r in sub) / m, 4) if m else None,
            "exact_tier1_tier2_agreement": round(sum(r[2] for r in sub) / m, 4) if m else None,
        })

    mean_conf = sum(r[0] for r in rows) / n
    return {
        "channel": "model×model proxy (Pass C vs A∩B unanimous consensus; NOT human gold)",
        "n_ab_consensus": n,
        "mean_self_reported_confidence": round(mean_conf, 4),
        "coarse_agreement_rate": round(sum(r[1] for r in rows) / n, 4),
        "exact_tier1_tier2_agreement_rate": round(sum(r[2] for r in rows) / n, 4),
        "ece_10bin_coarse": ece_c,
        "ece_10bin_exact_tier1_tier2": ece_e,
        "bins_exact": bins_e,
        "bins_coarse": bins_c,
        "abstention_curve": curve,
    }


