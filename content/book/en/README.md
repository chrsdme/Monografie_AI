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
