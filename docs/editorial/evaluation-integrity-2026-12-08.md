# Editorial audit: integrity of independent evaluation

Baseline: edition 1.3.3, fe0aea9556c160ea9dd1cf7343ce0d4672b7e3ba.

Reader feedback identified the distinction between a separate verifier and an independently protected verification mechanism. Existing sections covered separation of roles, deterministic checks, hidden tests, and least privilege, but did not state explicitly that the worker must not be able to alter acceptance tests, reference data, grader configuration or authoritative verdicts.

Changes in both languages:
- 13.4 and 14.12: independent identities, protected criteria, authoritative acceptance policy.
- 16.4: protected evidence, missing evidence is not success, audit retention.
- 17.4 and 17.11: development versus acceptance tests, evaluation tampering versus reward hacking, double-booking teaching example, isolation, provenance, fail-closed acceptance, METR evidence and limitations.
- 18.1: enforce permissions beyond prompts.
- Appendix C.7: six positive/negative control cases for evaluator integrity.
- Appendix A: three definitions and matching bilingual glossary map.
- Bibliography S119 and S120: OpenAI third-party evaluation guidance and METR November 2026 report, Appendix G. Sources checked 8 December 2026.

Nine canonical fragment pairs changed; SHA-256 binding and citation parity preserved. The protocol's control cases are design acceptance criteria, not claimed runtime results. This is a targeted editorial audit, not a certification of deployed infrastructure or a full independent audit of the entire book. CI build, PDF rendering and final publication pending. Edition/date/changelog/archive handled by the established release pipeline.
