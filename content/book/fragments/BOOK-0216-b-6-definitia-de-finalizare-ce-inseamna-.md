## B.6. Definitia de finalizare: ce inseamna "gata"

O sarcina de implementare se declara terminata doar cand exista un rezultat identificabil si criteriile obligatorii au trecut. Exemplu: codul compileaza, testele relevante trec, modificarile au fost inspectate, versiunea finala este versionata si limitarile cunoscute sunt consemnate. Daca testul nu a putut fi rulat, statusul este "neverificat", nu "PASS". Daca era nevoie de o verificare fizica si ea nu s-a facut, un build reusit nu o inlocuieste.

Pentru o analiza, definitia poate fi alta: exista surse, datele sunt actuale, calculele se pot reproduce si incertitudinile sunt identificate. Pentru un raspuns de suport, trebuie verificate datele despre client si politica aplicabila.

**Principiul comun:** o declaratie de succes nu inlocuieste dovada pe care o cere sarcina.

Inainte de ACCEPTED, politica verifica identitatea evaluatorului, revizia aprobata a criteriilor, digest-ul artefactului integrat, mediul si manifestul protejat al rezultatelor, inclusiv testele obligatorii executate, esuate sau omise. Lipsa unei dovezi obligatorii, evaluatorul indisponibil sau un artefact diferit inseamna NOT_VERIFIED. Aprobarea se leaga de acelasi artefact si de manifest, nu de un raport editabil de worker. Vezi C.7.

