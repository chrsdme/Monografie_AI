# English edition working directory

This directory is an unpublished English translation of the canonical Romanian Studio manuscript. It is not a second independent book. English files are keyed by the stable Romanian BOOK identifiers; the Romanian manifest controls order. Each record binds the exact current Romanian bytes and exact English bytes using SHA-256. Translation statuses are draft or reviewed. Draft does not imply independent editorial review.

## Current batch

- Part I, chapters 1-5, all 38 fragments.
- British English, all prose and numbered headings translated; technical names and source identifiers preserved.
- Citation identifier multiset, heading depth and numbering, paragraph counts and code fence counts checked against the source for this batch.
- No complete English manuscript, EN Wiki, PDF, public navigation or release change is included yet. This branch is not intended for publication until translation, semantic review, bilingual build and release gates are complete.
- Generated release front matter and changelog fragments must be synchronised against the final release baseline before publication. Do not update source hashes blindly after Romanian edits: compare changes and revise translations first.

## Next batches

Translate the remaining Romanian fragments in canonical order, preserving examples, code, tables, citations, figures and technical meaning. Track each in manifest.json. English site and PDF generation must fail closed if a required translation is absent or stale; no silent Romanian fallback on English pages. English is intended as the default website root, with Romanian under /ro/ and an accessible equivalent-page language selector.

## Translation validation commands

```sh
python tools/bilingual.py --repo . status
python tools/bilingual.py --repo . check
python tools/bilingual.py --repo . assemble --output monograph-en.md
python -m unittest discover -s tests -p 'test_bilingual.py' -v
```

The status command permits missing entries during translation but rejects stale or inconsistent registered files. Check and assemble require complete coverage and reviewed status; `--allow-draft` permits complete local draft previews only. Assembly writes under `.studio-local` and never changes the Romanian master. The six fixture tests cover partial/draft handling, missing and unknown IDs, stale source, altered translation and citation loss, output path escape and source conflict. These tests were run locally with all six passing against the exact committed script and test bytes, verified by SHA-256. No full production build or CI is claimed for this draft branch.

## Part II completion

Chapters 6-9 are fully translated in draft form. The registry now holds 86 fragments across Parts I-II, all bound to their Romanian source bytes. Structural checks for this batch covered headings and numbering, source citations, original link targets, paragraph blocks, code fences, table rows, figures and list counts. Figure 1 caption and alt text are translated; its SVG still requires English localisation. Existing Romanian internal link destinations are intentionally preserved until the bilingual route map is implemented. Illustrative logs and code comments may be translated while executable identifiers remain unchanged. No semantic review or production release is claimed.

The archive PR #51 was merged after the draft branch was created; its additional release metadata and changelog need reconciliation before final translation and publication. Current translated chapters are unaffected.

## Part III completion

Chapters 10-15 are translated in full as drafts. 56 fragments added in two batches; the registry now contains 142 fragments across Parts I-III. Source SHA-256, heading levels and numbering, citation IDs, original Markdown link destinations, paragraph blocks, code fences, table rows, images and list counts checked per fragment. Inline code strings also compared for chapters 13-15. Figure captions and alt text for figures 2-7 are translated; the SVG text remains to be localised. Internal links remain unchanged pending the bilingual route map. The YAML example keeps field names and identifiers; human-readable example values and text diagrams are translated. No independent semantic review, full build or publication claimed. Source baseline remains the pre-archive 274-fragment snapshot; edition 1.2.14 on main has 275 fragments after the archive changelog addition.

## Part IV completion

Chapters 16-20 translated as drafts. Citation, heading, link, block and inline-code parity checked per fragment (Romanian thousands notation 11.520 localised as 11,520). Figure 8 text still requires localisation. Existing legal and technical claims translated as written, not independently reverified in this round.

## Part V completion

All 22 numbered chapters are translated in draft form, including the illustrative pseudocode, case-study tables and YAML configurations. Human-readable pseudocode has been localised; executable configuration identifiers are retained. All original citation IDs and link destinations retained. Structural checks passed. The remaining material consists of front matter, Appendices A-E and bibliography. Independent semantic review, SVG localisation, bilingual publishing and full production builds remain open.

## Complete manuscript draft

All 275 canonical fragments of archived Romanian edition 1.2.14 are represented in the English registry, including the introduction, 22 chapters, appendices, glossary, bibliography and edition history. All translations remain draft pending semantic review and publication validation. No production bilingual website or PDF is claimed by this milestone.
