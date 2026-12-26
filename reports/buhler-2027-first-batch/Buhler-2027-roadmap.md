# Bühler 2027 · Russian-first concordance across 48 lessons

## December acceptance
Account for every rule and exercise in the pinned Russian edition, including both translation directions. Preserve subitems and distinguish alphabet, paradigm and reading material where present. Record a source location, search outcome and reason for every item. Select word occurrences when they instantiate the rule being taught or an ambiguity changes the translation. Keep the reason for selection. Separate inventory completion from verified links and unanswered questions.

## Architecture and ownership
| Record | Owner and identity | How readers use it |
|---|---|---|
| Lesson, rule, exercise | SanskritGrammar. Pin edition and revision. Reuse HB claim and sentence IDs where present; assign source-local IDs for gaps. Keep printed numbering and an excerpt alongside the locator. | Open the original passage and see which questions have been investigated. |
| Word occurrence | SanskritGrammar. Identify the source item, surface span, segmentation and parse alternatives. Distinguish textbook wording, editorial keys and corpus examples. | Move from a form through its lemma, derived stem or root to candidate dictionary records. |
| Russian lexical evidence | kosha and source dictionary retain native IDs. Start with Kochergina 1987. Inventory other Russian dictionaries by edition, language of gloss, accessible text, identifiers and reuse terms before adding them. | Show a Russian gloss with a source locator. Keep homonyms separate. A normalized key retrieves candidates; a contextual sense requires evidence. |
| Russian grammatical evidence | Link separately to Kochergina’s grammar, the relevant Zalizniak work, and available Knauer witnesses. A Frazy parallel documents a sentence. A rule comparison needs both formulations, conditions and exceptions. | Show whether two sources teach the same topic, make equivalent claims, narrow a rule or disagree. |
| Whitney stream | Link a descriptive claim to a verified section and quoted scope, including register or period where relevant. | Report usage and description. Identify actual frequency counts and their population separately. |
| Pāṇini stream | Record the derivational question, applicable sūtra, conditions and necessary dependencies. Check their applicability to the selected form. | Show the supported derivation or the missing step. A graph ID alone establishes only the citation. |
| Corpus evidence | DCS owns the text and locus. Preserve witness, observed form and available token identity. Record corpus version, count unit and denominator for frequency claims. | Open an attested example and return to the lesson. A later textbook parallel has its own relation. |

Reuse the published pilot renderer and reverse index, existing lesson concordance and sentence-reuse catalogue. Generalize the two manually selected occurrences only after the pilot tests cover a homonym, a derived stem, a variant reading and an absent witness. Keep Russian and international evidence in separately versioned rows. Changes to a dictionary or source revision should invalidate affected links only.

## Execution and proposed checkpoints
1. **Q1 · Establish the denominator.** Pin the edition; enumerate all 48 lesson boundaries; count rules, exercises and subitems per lesson. Reconcile automatic extraction against headings, numbering and source spans. Inventory Russian sources. Process XVIII and XXX end to end, starting with kāraya and taptum. Test one rule in each international stream as soon as its Russian pass is documented.
2. **Q2 · First production batches.** Target 24 lessons cumulatively, including the pilots. Group by measured item count and complexity. Produce Russian dictionary links, rule comparisons and worked-key pointers first. Release eligible batches immediately to separate Whitney and Pāṇini queues. Use Anki and the answer PDFs with exercise direction and page or paragraph recorded.
3. **Q3 · Whole-book Russian pass.** Target 48 lessons inventoried and Russian searches documented. Prioritize ambiguous forms and high-impact disagreements. For missing or inaccessible Russian witnesses, record which source was searched and where the gap lies. Continue the two international queues at their measured throughput.
4. **Q4 · Reconcile and publish.** Check every inventory item against its source, rerun links and reverse navigation, publish per-lesson coverage for each stream and an unresolved list. Include non-Russian dictionary candidates after the Russian pass where they clarify a lexical question. Set international numerical targets after Q1 throughput is known. The 48-lesson commitment applies to inventory and documented searches.

## Cheap-lane work order
Run deterministic extraction and exact ID lookups before model calls. Give DeepSeek bounded batches of excerpts with IDs and candidate witnesses. Require structured results containing source locations, evidence, status and rationale. Validate that quoted spans exist, referenced records resolve and return links land on the original occurrence. Quarantine fuzzy joins and unsupported senses. Cache results by source revision and prompt version, rerun changed items only, log cost per accepted item and cap each batch against its estimate. No extra human hours assumed; unresolved readings remain visible. A model-assisted comparison has provisional status until the cited evidence supports it.

## Measurement and release gates
For every lesson publish inventoried/expected items; selected word occurrences with reasons; Russian entry links/selected occurrences; justified senses/selected occurrences; and working return links/linked occurrences. For each grammar stream publish applicable rule questions, searched questions, supported conclusions, unresolved questions and exclusions with reasons. Distinguish unanswered from inapplicable. Keep DCS attestation and later textbook parallels in separate columns. Run the existing retrieval regression for the five Knauer witnesses and one Kochergina witness. Generated-page consistency and source resolution gate publication; model agreement alone cannot establish linguistic accuracy.

## First implementation batch
Freeze XVIII and XXX input revisions, export their item manifests, seed the two published occurrences, add Russian dictionary candidates and source-located grammar comparisons, then generate the reverse index. Verify the corpus/example distinction for kāraya, the Knauer parallel for taptum, and the treatment of unavailable Russian senses. Produce two lesson reports and separate Whitney/Pāṇini outputs. Use their measured cost and throughput to size subsequent batches.

[Published pilot](https://gasyoun.github.io/SanskritGrammar/grammars/LessonConcordance/occurrence_roundtrip/) · [Kochergina dictionary join and its limitations](https://github.com/gasyoun/kosha/blob/main/data/concordance/KOCHERGINA_JOIN_BUILD_REPORT.md)

## 13 December scoped extension

MG added XXXI to the review comparison. See [three-lesson acceptance and cheap-model continuation](THREE-LESSON-ACCEPTANCE.md). This does not authorize the remaining lessons, merge or publication. Keep the three-lesson scholarly gates separate from structural lint success.