### 18.1. O instructiune nu e un lacat

Un agent poate primi instructiunea "nu sterge fisiere". Reduce probabilitatea unor actiuni nepotrivite, dar nu e o bariera de securitate. Daca unealta expune o functie capabila sa stearga un director, iar agentul are credentialele necesare, riscul e real. Solutia e sa controlezi drepturile in sistemul de fisiere, in API si in mediul de executie.

**Principiul privilegiului minim** spune ca o componenta trebuie sa aiba doar accesul necesar sarcinii ei. Un agent Research care consulta documentatie nu are nevoie de token pentru publicarea in productie. Un agent QA poate primi acces de citire la cod si la rezultatele testelor, fara posibilitatea de a modifica implementarea pe care o verifica.

Acelasi principiu protejeaza evaluarea insasi: identitatea workerului nu trebuie sa poata modifica testele obligatorii, datele de referinta, configuratia de verificare sau verdictul independent. Drepturile se impun si se testeaza la nivelul sistemului de fisiere, al serviciilor si al pipeline-ului de livrare, nu doar printr-o instructiune de tipul "nu schimba testele". Un raport scris de worker este o afirmatie de verificat, nu o dovada autoritativa. Pentru un exemplu de arhitectura si controale negative, vezi sectiunea 17.11 si Anexa C.7.

