#### Ce ar trebui sa blocheze publicarea

Publicarea nu trebuie sa depinda de un "QA spune PASS" scris liber. Un contract de acceptare poate cere: build reusit, teste obligatorii trecute, verificari de securitate fara defecte critice cunoscute, backup sau metoda de revenire, un artefact versionat si aprobare pentru productie. Unele verificari se executa automat, altele cer decizie umana. Orchestratorul poate strange dovezile, dar nu trebuie sa inlocuiasca politica de livrare.

In particular, suitele obligatorii provin dintr-o revizie aprobata si protejata de worker, iar verificatorul autorizat ruleaza testele pe artefactul integrat identificat prin digest. Un raport editabil de dezvoltator nu este dovada finala; testele absente, omise fara autorizare, dovezile incomplete si diferentele de versiune produc NOT_VERIFIED. Politica de release verifica manifestul rezultatelor si aprobarea legata de acelasi artefact (17.11, C.7).

