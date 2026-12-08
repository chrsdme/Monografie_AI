## B.5. O inregistrare de executie pe care o putem audita

```text
run_id: 2026-10-13-00042
agent_class: QA
agent_config_version: 1.3
model_identifier: model/version, daca este disponibil
request_id: ticket-122
input_reference: cerere-122-rev2
context_sources: [spec-122, policy-returns-rev5]
tool_calls: [nume, argumente validate, moment]
tool_results: [status, identificator, verificari]
output_artifact: review-122.md
candidate_artifact_digest: sha256-calculated-by-verifier
approved_criteria_revision: immutable-ref
worker_identity: authenticated-id
evaluator_identity: authorised-id
runner_environment_version: pinned-ref
required_tests: [check-schema, check-total]
tests_executed: 2
tests_failed: 0
tests_skipped: 0
verification_manifest: protected-ref
independent_checks: [check-schema PASS, check-total PASS]
final_status: ACCEPTED / REJECTED / ESCALATED / NOT_VERIFIED
owner_approval: required / not_required / approved
approval_bound_to: candidate_digest + verification_manifest
```

Nu orice jurnal trebuie sa pastreze integral continutul sensibil al documentelor. Poti pastra referinte, hash-uri, metadate si rezultate de verificare, iar continutul brut doar daca politica de securitate si nevoia de audit il justifica. Cu cat sistemul vorbeste cu mai multe aplicatii, cu atat conteaza mai mult corelarea prin `run_id`.

Acesta este un sablon ilustrativ. Workerul poate furniza jurnalul diagnostic, dar digest-ul, manifestul de rezultate si verdictul autoritativ sunt produse si protejate separat. Rezultatele lipsa, testele omise fara aprobare sau nepotrivirea artefactului blocheaza acceptarea.

