# Reader feedback: bilingual editorial response

Baseline: edition 1.3.2, 0518fbbbedeeb9df7f3b77bbe1aa75b824c81c1b. Proposed changes, pending CI and owner review. No archive has been altered.

| Feedback | Change | Evidence / acceptance |
|---|---|---|
| A2A discoverability | Sections 7.4 and 14.5: comparison, Agent Card, Message, Task, artefacts, state and trust limits | S113 official specification; existing S37 |
| Intent | Section 15.1 explicitly relates intent to four disciplines, section 6.7 and Appendix B.8 | Existing S42/S43; not a universal taxonomy |
| Reading paths | Editorial note in both languages distinguishes introductory and implementation prerequisites, includes beginner/builder routes and glossary link | Chapter and glossary links validated in CI |
| Privacy | Sections 16.4 and 18.7 cover allowlist/redaction, retention, deletion across derived stores, backups and restoration tests | S114-S116, S118; example periods are not legal limits |
| Measured case | Section 21.6 adds METR's randomised field study, historical result and 2026 follow-up limitations | S117; external human/AI experiment, not production deployment or local experiment |
| English anchors | English rendered heading IDs and Romanian compatibility aliases; language switch maps EN primary ID to RO ID | HTML link audit and Playwright test; PDF IDs intentionally unchanged |

The /en/ landing URL is retained as a redirect because the canonical English URL is the site root.

Changes are paired in eight Romanian canonical fragments and the English registry. Source hash and citation parity were checked at edit time; independent editorial review remains pending. CI must verify full build, PDF outline, archive safeguards, links and browser navigation before merge.

Sources accessed 8 December 2026: official A2A specification, ICO retention and erasure guidance, OpenTelemetry sensitive-data guidance, EU GDPR, METR's 2025 study and 2026 update.

The release workflow, not this editorial branch, controls edition/date/changelog and creates the next immutable PDF archive.
