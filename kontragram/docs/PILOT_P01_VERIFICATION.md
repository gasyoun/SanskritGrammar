# Pilot P-01: source verification for `SANDHI.stop.devoicing_before_surd`

_05-12-2026 · checked against the digitized texts in this repository · not a review sign-off_

| Source | Cited place | What the text says | Result |
|---|---|---|---|
| АГ-80 | §29 ¶1, phrase «В положении перед глухими шумными согласными звонкие шумные…» | States devoicing of voiced obstruents before voiceless obstruents, with examples (ско[б]очка — ско[п]ка). The phrase opens ¶1. | Confirmed |
| Whitney | §159 (whole section, no letter) | General rule: surd and sonant collision is avoided mostly by regressive assimilation. Examples cover both directions: átsi, átti, atthás, attá (devoicing) and çagdhí, jyóg jīva (voicing). | Confirmed; `(?)` stays because the section is shared with `voicing_before_sonant` |
| Pāṇini | 8.4.55 *khari ca* | Read on 05-12-2026 on the sanskritdocuments.org mirror of the ashtadhyayi data: when a *khar* follows, *car* replaces *jhal*, in *saṃhitā* (anuvṛtti from 8.2.108). The Kāśikā gloss gives the same, with bhettā, bhettum, bhettavyam, yuyutsate, āripsate, ālipsate. The page numbers the sūtra 8.4.55 in the Kāśikā heading and 8.4.54 in the Bālamanoramā/Kaumudī numbering; the repository ID follows the Kāśikā numbering. | Confirmed (sūtra and Kāśikā gloss) |
| Zalizniak 1978 | §43 п.1 (planned) | Says that final k, ṭ, t, p are voiced before every sound except voiceless consonants. It does not state devoicing; it implies no voicing before a surd. | Indirect only |
| Zalizniak 1978 | §34 А (found) | Voiced obstruents become voiceless at word end and before s (g, gh → k; d, dh → t; b, bh → p). | Direct but narrow |
| Zalizniak 1978 | §36 п.1 (found) | Voiced obstruent + t, th gives a voiceless cluster (g+t → kt, d+t → tt, b+t → pt). The dh column shows the opposite (g+dh → gdh). | Direct, internal sandhi |

**Correction to the plan.** The roadmap names §43.1 as the missing Zalizniak locus. The text confirms it only indirectly; the statements of devoicing proper are in §34 А and §36 п.1. All three are now bound to the category as `draft` with `(?)` and a note saying which is direct. The choice is the author's: drop §43 п.1 if an indirect statement should not count as a locus.

**Not checked:** other Whitney sections that may state the devoicing separately; Vasu's translation and the other commentaries on 8.4.55 (the repository still holds no sūtra text, only IDs); the neighbouring sūtra 8.4.56 *vā 'vasāne* (optional devoicing at pause), which is a separate category; whether АГ-80 treats the same facts elsewhere (§§ beyond 29).

**For P-02, without verdicts.** The three pairs differ in what they describe: АГ-80 gives a positional phonetic rule of Russian; Whitney gives a graphic-morphological rule of Sanskrit assimilation covering both directions; Zalizniak splits the facts across three sections by position (word end, internal, external). Each pair needs its own judgment.
