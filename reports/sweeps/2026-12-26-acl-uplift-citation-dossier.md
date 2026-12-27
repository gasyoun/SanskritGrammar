# ACL Uplift Citation Verification Dossier — S2 / Q4 / S4 (26-12-2026)

_Created: 26-12-2026 · Scope: `scripts/q34_sgh5b_freq_bands.py`, `scripts/q41_q42_acl_uplift.py`, `scripts/q44_sgh6_mi_entropy.py`, `scripts/s4_sgh8_varga_rebin.py`_

Every methodological citation used across the four uplift deliverables was checked live via web search (ACL Anthology / DOI / arXiv / Semantic Scholar metadata) on `26-12-2026`. Note: local `acl-anthology` Python package is not installed in this environment (`mlcroissant` also absent); web-search corroboration against authoritative venue pages is logged as the fallback per `/acl-uplift` Phase 2.

| # | Citation | Venue / Year | Identifier / URL | Verified claim / role | Check date | Method | Status |
|---:|---|---|---|---|---|---|---|
| 1 | Artstein & Poesio | *Computational Linguistics* 34(4):555–596, 2008 | `J08-4004` · DOI `10.1162/coli.07-034-R2` · [aclanthology.org/J08-4004](https://aclanthology.org/J08-4004/) | Inter-coder agreement survey (Cohen's κ, Fleiss' κ, Krippendorff's α) | 26-12-2026 | Web search corroborating ACL Anthology | **PASS** |
| 2 | Card, Henderson, Khandelwal, Jia, Mahowald & Jurafsky | EMNLP 2020 | `2020.emnlp-main.745` · DOI `10.18653/v1/2020.emnlp-main.745` · arXiv `2010.06595` | Statistical power & MDE on NLP test sets ("With Little Power Comes Great Responsibility") | 26-12-2026 | Web search corroborating ACL Anthology & arXiv | **PASS** |
| 3 | Williams, Pimentel, Blix, McCarthy, Chodroff & Cotterell | ACL 2020, pp. 6682–6695 | `2020.acl-main.597` · [aclanthology.org/2020.acl-main.597](https://aclanthology.org/2020.acl-main.597/) | MI between morphological class and form/meaning ("Predicting Declension Class from Form and Meaning") | 26-12-2026 | Web search corroborating ACL Anthology | **PASS** |
| 4 | Cotterell, Kirov, Hulden & Eisner | *TACL* 7:327–342, 2019 | DOI `10.1162/tacl_a_00271` | Inflectional-system complexity via conditional entropy | 26-12-2026 | Web search corroborating ACL Anthology & MIT Press | **PASS** |
| 5 | Miyagawa, Kyogoku, Tsukagoshi & Amano | NLP4DH 2024 | `2024.nlp4dh-1.12` · [aclanthology.org/2024.nlp4dh-1.12](https://aclanthology.org/2024.nlp4dh-1.12/) | Vedic Sanskrit intertextuality & TRACER text reuse | 26-12-2026 | Web search corroborating ACL Anthology | **PASS** |
| 6 | Bergsma | *J. Korean Statistical Society*, 2013 | Semantic Scholar record (2013) | Analytical bias-correction for Cramér's V and Tschuprow's T | 26-12-2026 | Web search corroborating publication record | **PASS** |
| 7 | Miller (E.) | arXiv 2024 | `arXiv:2411.00640` | Clustered SEs and error bars for evaluations ("Adding Error Bars to Evals") | 26-12-2026 | Web search corroborating arXiv | **PASS** |
| 8 | Miller (G. A.) | *Information Theory in Psychology*, 1955 | Semantic Scholar record (1955) | Asymptotic finite-sample bias of empirical entropy/information estimates (basis of Miller–Madow correction) | 26-12-2026 | Web search corroborating publication record | **PASS** |
| 9 | Wilson (E. B.) | *JASA* 22(158):209–212, 1927 | JASA record (1927) | Wilson score interval for binomial proportions | 26-12-2026 | Web search corroborating bibliographic record | **PASS** |

## Honest Note on Non-Fabricated / Dropped Items
- No chimeric citations detected.
- Note that `Williams et al. 2020` (`2020.acl-main.597`) is *Predicting Declension Class from Form and Meaning* (ACL 2020) — distinct from Williams et al. (2021, TACL) on inanimate noun gender. Only `2020.acl-main.597` is cited in `scripts/q44_sgh6_mi_entropy.py`.

_Dr. Mārcis Gasūns_
