# Studio reconciliation after PR #42

Date: 2026-12-07. Base merge: a31f06d52fe746b742978843fa4436f99819c359. Pre-merge baseline: 7073221c0487ebc56ed7e37b94d6ab1f20c0b74e.

The publication workflow failed before installing build dependencies because the manuscript had been updated without its canonical Studio fragments. No PDF or Pages deployment was produced by that run.

- Original manifest: 259 fragments. Every existing fragment was verified against the Git tree's byte length and Git blob SHA-1 by slicing the previous manuscript in manifest order. The reconstructed baseline SHA-256 matched the manifest.
- The merged manuscript was independently checked against its Git blob hash. The difference consists exclusively of nine insertions; all other bytes are unchanged.
- 11 new heading fragments with fresh IDs (BOOK-0260–BOOK-0270); existing IDs and paths preserved. Glossary and bibliography additions projected to their existing owners. 270 total fragments.
- Reassembled UTF-8 text equals the merged manuscript byte for byte; SHA-256: `c9eb8be08379e0e17290370c687a933ebfece5f05cb201b2598ab434f9a9d975`.
- The master manuscript itself is unchanged by this reconciliation. The edition remains 1.2.10 in the source; the existing publication process must assign the next edition on a non-archive merge. No archival PDF was modified and no guard was disabled.
- This is an integrity repair, not certification of the editorial audit, English edition or the site. Python/CI/full build not executed in this environment; validate before merging. The audit document's earlier main-unchanged statement is historical, not current.
