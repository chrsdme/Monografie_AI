# Full-text audit 1.3.4 - remediation ledger

Baseline: aa1ec1380bd635e17b8a6d13b444fcb66a57869b. Date: 8 December 2026. Corrections apply to RO/EN canonical fragments, master, and translation manifest. Historical PDFs remain immutable; edition/date/changelog/archive use the established pipeline.

| Finding | Remediation |
|---|---|
| A01 | Remove redundant manual anchors; require unique HTML IDs and bibliography ID parity in rendered site checks. |
| A02 | Correct S21/S22/S23/S25/S36 title markup, original RO title plus EN translation. |
| A03-A05 | RO decimal notation and grammar; preserve old 22.7 anchor. |
| A06 | AI Act Articles 111(4), 113(3)(a) and high-risk scope; consolidated text added to S32. |
| A07 | Top-p smallest probability-ordered prefix, including glossary. |
| A08-A09 | Three kinds of evidence, Part V/21.6; historical anchors; clarify incident-count lower bound. |
| A10-A11 | Business-operation identity, atomic reservation, cumulative refund limit, provider-key expiry and UNKNOWN reconciliation; E1-E4 and B.8. Existing sandbox simulator is not claimed to implement these stronger controls. |
| A12 | B.2/B.3/B.5/B.6, 21.2 and 22.4 align independent acceptance criteria, digest, runner, manifest and NOT_VERIFIED. |
| A13-A14 | Untrusted candidate content, independent evidence monitoring and failure/adversarial acceptance controls in 16.4, 17.11/12 and C.4/C.7. |
| A15 | Closed Pydantic schema ConfigDict(extra="forbid"). |
| A16 | Idempotency concerns intended effect, not exactly-once delivery; glossary and 19.2. |
| A17 | Metric denominators, disjoint illustrative errors and statistical limits in C.3/C.9. |
| A18 | Declared uncertainty versus calibrated scores and verified evidence, 8.7/21.1. |
| A19 | GraphRAG, independent verification, verifiable final state glossary. |
| A20 | Total cost per distinct accepted task, undefined for zero denominator. |
| A21 | Model-based spam filter example. |
| A22 | Conditional cache economics in glossary. |

Existing source IDs remain unchanged (120). Design controls are proposed acceptance criteria, not evidence of production execution. This ledger addresses the textual remediation scope, not a second independent claim-by-claim audit. CI and published artifact verification remain separate acceptance steps.
