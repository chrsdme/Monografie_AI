# English edition and bilingual publication

The Romanian Studio manuscript remains canonical. English text is bound to the exact RO source and EN translation bytes by SHA-256. A pinned Git source snapshot supports a narrowly scoped release overlay: only the generated edition, date, cover, introductory release note, citation and end-of-book fields may be projected; new generated changelogs are translated using an allowlisted template. Any substantive change or mismatched translation hash blocks the build. No hashes or review statuses are silently updated.

The complete 275-fragment translation of 1.2.14 includes all 22 chapters, appendices, 201 glossary definitions and 112 sources. Generated release history is projected from the current Romanian edition. The English publication is a **structurally validated translation, with independent editorial review pending**, explicitly disclosed on the site and in the English PDF. Source audit limitations remain in the Hysen Labs editorial ledger. The review status of the registry remains draft until a separate review is actually performed.

Production: EN at the site root, RO at /ro/. Existing page paths and Romanian section IDs remain valid in both locales. English HTML headings expose English primary IDs and retain historical Romanian IDs as compatibility aliases; the English PDF retains shared IDs. Legacy chapter URLs open the English equivalent; the language selector maps English primary IDs to their Romanian counterparts. The /en/ landing URL redirects to the canonical English root. The historical Romanian PDF URL is retained unchanged. Search and navigation are localised. The combined sitemap includes both languages. The existing Tech design and public feedback form are retained.

## Validation

Run from the repository root with full Git history and the existing rendering dependencies:

```sh
python tools/bilingual.py --repo . check --allow-draft --release-overlay
python tools/bilingual.py --repo . assemble --allow-draft --release-overlay --output Monograph_EN.md
python tools/bilingual_site.py --repo . --publish
```

The last command builds the production-shaped website and PDF files in .studio-local/bilingual-preview/site, not a deployment. Without --publish it creates an unpublished, noindex preview. The main Pages workflow first generates and archives RO, then uses that exact verified RO PDF for both public download locations, generates EN, archives EN under the same edition, validates both sites, and deploys only after success. Existing historical English PDF bytes may be reused only when edition, source fingerprint and PDF hash match. Archive PRs persist both immutable edition copies and publication metadata. The established RO archive policy remains in place.

The PR includes the existing generated 1.2.15 Romanian archive from PR #53, unchanged. No published archive is replaced. A separate declared edition 1.3.0 is prepared for the bilingual launch.

## Remaining editorial limitations

Independent semantic review of all translations, complete access to unavailable Hysen Labs source pages, and manual inspection of every PDF page are not claimed. Structural, build, link, outline and browser evidence are reported separately. This is not a certification of technical facts or translations. Use the feedback form to report corrections.
