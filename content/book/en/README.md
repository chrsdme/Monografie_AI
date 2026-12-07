# English edition (unpublished)

The English manuscript is a translation of the canonical Romanian Studio manuscript, not a separate editorial source. The Romanian manifest controls ordering. Each English fragment is bound to the exact source and translation bytes using SHA-256.

## Baseline and coverage

- Romanian edition: 1.2.14, archived through PR #51.
- Source snapshot: `d8af46f9de70d62bff63065a4893a2808ee75161`.
- All 275 canonical fragments are represented, covering 22 chapters, appendices A-E, 201 glossary definitions and 112 bibliography entries.
- All translations remain **draft**. Structural checks do not substitute for independent semantic and technical review.
- British English is used; source IDs, technical identifiers, examples and edition provenance are retained. The English glossary has its own alphabetical order and a RO/EN term mapping.
- Figure captions and alternative text are translated; the original eight SVG diagrams still need English localisation.
- Original internal references are retained until locale-specific routing is implemented. The English table of contents uses translated titles and candidate anchors that must be checked against rendered output.
- Historical technical and legal claims have been translated as written; this does not constitute a new verification of every source. The earlier Hysen Labs source audit remains incomplete where access or available extracts were insufficient.

## Validation and preview

```sh
python -m unittest discover -s tests -p 'test_bilingual.py' -v
python tools/bilingual.py --repo . status
python tools/bilingual.py --repo . check --allow-draft
python tools/bilingual.py --repo . assemble --allow-draft --output Monograph_EN.md
```

The last command produces `.studio-local/Monograph_EN.md`. The preview flag is deliberately opt-in; it does not authorise publication. Without it, check and assemble require reviewed status. Missing or stale fragments, modified source bytes, modified translation bytes, incompatible headings and citation/fence mismatches are rejected. Do not refresh a source hash without actually reviewing its corresponding translation.

The draft PR workflow checks the entire translation and uploads a Markdown preview. Existing Romanian build and archive workflows remain unchanged.

## Publication acceptance criteria

Do not merge this draft as a bilingual release. Complete and validate all of the following on the same branch:

- [ ] Review every English fragment against the Romanian source; verify translated glossary definitions, examples, tables, numbers, code and references. Record reviewed status only after review.
- [ ] Localise all eight SVG diagrams and verify captions, layout and alt text in both languages.
- [ ] Translate supplementary wiki pages, navigation, home page, article pages, collections, contribution and feedback information.
- [ ] Generate English at the site root and Romanian at /ro/ using a single explicit page/anchor mapping; keep existing Romanian deep links functional via redirects or compatibility anchors. Do not silently substitute Romanian on English pages.
- [ ] Provide an accessible top-right EN/RO selector using UK/Romanian flags and text labels, preserving corresponding page and section where available. Test desktop, mobile, keyboard and both themes.
- [ ] Build locale-specific search, page metadata, canonical and alternate-language links. Audit every internal link, citation, image and download.
- [ ] Generate and validate English and Romanian PDF editions, including complete outlines, page links, figure rendering and edition metadata.
- [ ] Extend Studio/release automation so both languages have consistent edition number, date and changelog, and immutable per-language archives. Keep the established Romanian archive and filename compatibility. Test repeated builds and concurrent archive operations.
- [ ] Run the complete unit, build, browser and PDF validation suites. Resolve any regressions before marking the PR ready for review.
- [ ] Decide the release version only after all publication gates pass; do not relabel the current 1.2.14 draft as a published 1.3.0.

## Scope boundary

This branch milestone is the complete **text translation draft** and translation validator. The production website remains Romanian and the English PDF is not yet generated. No bilingual production release or completed source audit is claimed.
