# A64 Citation Verification Dossier

_Created: 26-12-2026 · Check method: live programmatic queries against ACL Anthology `.bib` endpoints, arXiv Atom API, and Crossref REST API_

Every citation retained in `DRAFT_compound-type-kappa_A64.md` is verified below. Chimeric check: author list, exact title, venue, year, and DOI/URL all cross-checked against canonical upstream metadata on 26-12-2026.

| # | Cite Key / Ref | Verified Title | Canonical ID / URL / DOI | Method | Check Date | Status |
|---:|---|---|---|---|---|---|
| 1 | Artstein & Poesio (2008) | Survey Article: Inter-Coder Agreement for Computational Linguistics | `J08-4004` · https://aclanthology.org/J08-4004/ · `10.1162/coli.07-034-R2` | ACL Anthology `.bib` | 26-12-2026 | PASS |
| 2 | Krishna et al. (2016) | Compound Type Identification in Sanskrit: What Roles do the Corpus and Grammar Play? | `W16-3701` · https://aclanthology.org/W16-3701/ | ACL Anthology `.bib` | 26-12-2026 | PASS |
| 3 | Hellwig et al. (2020) | The Treebank of Vedic Sanskrit | `2020.lrec-1.632` · https://aclanthology.org/2020.lrec-1.632/ | ACL Anthology `.bib` | 26-12-2026 | PASS |
| 4 | Sandhan et al. (2023) | DepNeCTI: Dependency-based Nested Compound Type Identification for Sanskrit | `2023.findings-emnlp.914` · https://aclanthology.org/2023.findings-emnlp.914/ · `10.18653/v1/2023.findings-emnlp.914` (also `arXiv:2310.09501`) | ACL Anthology `.bib` + arXiv API + Crossref | 26-12-2026 | PASS (upgraded from arXiv-only to canonical ACL Anthology ID) |
| 5 | Vallejo Vera & Driggers (2024) | Bias in LLMs as Annotators: The Effect of Party Cues on Labelling Decision by Large Language Models | `arXiv:2408.15895` · https://arxiv.org/abs/2408.15895 | arXiv Atom API | 26-12-2026 | PASS |
| 6 | Negi et al. (2026) | Large Language Models as Automatic Annotators and Annotation Adjudicators for Fine-Grained Opinion Analysis | `arXiv:2601.16800` · https://arxiv.org/abs/2601.16800 | arXiv Atom API | 26-12-2026 | PASS |
| 7 | Card et al. (2020) | With Little Power Comes Great Responsibility | `2020.emnlp-main.745` · https://aclanthology.org/2020.emnlp-main.745/ · `10.18653/v1/2020.emnlp-main.745` | ACL Anthology `.bib` | 26-12-2026 | PASS (new — power/MDE) |
| 8 | Plank (2022) | The "Problem" of Human Label Variation: On Ground Truth in Data, Modeling and Evaluation | `2022.emnlp-main.731` · https://aclanthology.org/2022.emnlp-main.731/ · `10.18653/v1/2022.emnlp-main.731` | ACL Anthology `.bib` | 26-12-2026 | PASS (new — HLV / soft labels) |
| 9 | Uma et al. (2021) | Learning from Disagreement: A Survey | `10.1613/jair.1.12752` (JAIR) | Crossref REST API | 26-12-2026 | PASS (new — disagreement / soft labels) |
| 10 | Miller (2024) | Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations | `arXiv:2411.00640` · https://arxiv.org/abs/2411.00640 | arXiv Atom API | 26-12-2026 | PASS (new — clustered SEs) |
| 11 | Gwet (2008) | Computing inter-rater reliability and its variance in the presence of high agreement | `10.1348/000711006x126600` (British Journal of Mathematical and Statistical Psychology) | Crossref REST API | 26-12-2026 | PASS (new — AC1 prevalence robustness) |
| 12 | Byrt et al. (1993) | Bias, prevalence and kappa | `10.1016/0895-4356(93)90018-v` (Journal of Clinical Epidemiology) | Crossref REST API | 26-12-2026 | PASS (new — prevalence/PABAK diagnostic) |
| 13 | Wilson (1927) | Probable Inference, the Law of Succession, and Statistical Inference | `10.1080/01621459.1927.10502953` (JASA) | Crossref REST API | 26-12-2026 | PASS (new — Wilson 95% CI) |

## Dropped / Corrected During Verification

- No citations were fabricated or dropped.
- **Note:** During probing, `2023.findings-emnlp.445` was checked and found to refer to a different paper (*INGENIOUS*); Crossref resolved Sandhan et al. (2023) DepNeCTI to its true canonical ACL Anthology ID **`2023.findings-emnlp.914`**, which replaces the arXiv-only link in the draft.

_Dr. Mārcis Gasūns_
