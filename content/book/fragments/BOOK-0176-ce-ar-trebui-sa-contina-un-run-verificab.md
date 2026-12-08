#### Ce ar trebui sa contina un run verificabil

```text
invoice_run_id
source_document_id + hash
source_received_at
extraction_model_or_method + version
fields_extracted + uncertainty_or_unknown
calibrated_score_if_available + calibration_version
field_evidence_reference + independent_validation_status
arithmetic_checks
supplier_registry_check
potential_duplicate_check
human_review_status
final_record_id (only after acceptance)
```

Nu toate campurile se logheaza ca text integral. Unele pot fi referinte la documente protejate. Important e sa poti reconstitui ce sursa a produs fiecare valoare.

Un scor declarat de model nu este probabilitate calibrata. Raportam separat incertitudinea declarata, scorurile calibrate pe un set de validare reprezentativ (daca exista) si dovada verificata pentru fiecare camp. Un scor mare nu autorizeaza acceptarea; valorile financiare se reconciliaza cu sursa si regulile aplicabile.

