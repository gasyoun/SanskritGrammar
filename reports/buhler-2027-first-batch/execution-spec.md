# H8816 · Execution specification for XVIII and XXX

This implements the [review plan](akshara-review-plan.md). No new lessons or publication. The [source manifest](akshara_verified.json) identifies the December snapshot. Restricted pages and extracted text stay outside Git.

## Input and assignment

Use only kf, Sru, tap, dfS in that order and mw, apte, pwg for each. Each primary request gets one lesson context and three short editorial paraphrases checked against the local snapshot. A separate blind request gets only the exercise or form and candidate evidence. Hide previous proposals. Use fresh conversations for the PWG kar headword and dṛś part-of-speech questions. These checks measure consistency within one model, not independent scholarly agreement.

## Output contract

Each primary row has a manifest key, a dictionary entry, a proposed contextual reading and a reason. Each blind check has a reading, a rejected alternative and a reason. Preserve the original response as an unreviewed receipt. Record the prompt, model and provider usage. Before reuse compare the prompt and the relevant source hashes. Reuse only exact matches. Do not treat a cached response as a new paid call.

## Verification and stop conditions

1. Check 12 unique keys and the local page and extracted text SHA-256 values against the manifest. Distinguish 11 exact heads from PWG kar for kṛ.
2. Reject unsupported numbering, false agreement across dictionaries and unlicensed object choices. Keep nominal PWG dṛś as negative evidence. Do not assign the idiom tapas taptum to a fabricated numbered sense.
3. Write a Russian decision table with one disposition per source. Link both lesson reports and count retrieval, exact matches, useful verbal evidence and contextual resolution separately. A model output is a proposal until checked against the original.
4. Rebuild the reports, test the extractor, check all links and ensure the working tree contains no source pages or private translations. Push only a review branch.

Limit DeepSeek Flash to four primary calls and two blind calls. Each has at most 2,000 input and 500 output tokens. Retries consume slots. Stop at 15,000 total tokens. Report usage separately from charges. Leave any unresolved rows explicit.
