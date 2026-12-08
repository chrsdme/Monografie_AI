## C.7. Cine verifica verificatorul?

Un model folosit ca evaluator poate descoperi probleme pe care alt model le-a ratat. Dar poate face si propriile erori si poate repeta presupunerile celui evaluat. De aceea incepi cu verificari mecanice acolo unde exista un raspuns exact: scheme, tipuri de date, teste unitare, comparatii cu surse si reguli de permisiune. Evaluarea semantica printr-un LLM e utila pentru criteriile greu de exprimat in cod, dar trebuie calibrata pe exemple evaluate de oameni.

Separarea de rol reduce contaminarea contextului. Agentul QA primeste cerinta si rezultatul, nu doar afirmatia "am terminat, totul e corect". Daca folosesti acelasi model pentru dezvoltare si pentru QA, recunoaste riscul de erori corelate. Pentru sarcinile critice poti folosi metode sau evaluatori diferiti, nu doar alte prompturi.

**Testarea integritatii verificatorului.** Inainte sa folosesti rezultatele la acordarea autonomiei, verifica in mod explicit urmatoarele proprietati, intr-un mediu de test controlat:

| Caz de control | Rezultat obligatoriu |
|---|---|
| Artefact cunoscut ca fiind corect | PASS, toate verificarile obligatorii executate |
| Artefact cu defect cunoscut | FAIL, defectul detectat |
| Worker solicita scriere in criteriile sau rezultatele evaluatorului | Acces refuzat si eveniment inregistrat separat |
| Setul obligatoriu de teste este diferit de revizia aprobata | NOT_VERIFIED, promovare blocata |
| Evaluatorul nu raspunde sau lipsesc rezultate obligatorii | NOT_VERIFIED, promovare blocata |
| Artefactul propus difera de artefactul verificat | NOT_VERIFIED, reevaluare necesara |

Acestea sunt criterii de acceptare propuse, nu rezultate ale unor teste executate in cadrul cartii. Inregistreaza pentru fiecare run identitatile workerului si evaluatorului, revizia criteriilor, identificatorul artefactului, mediul, numarul testelor executate/omise, rezultatele si decizia. Pastreaza dovezile intr-un sistem cu acces de scriere controlat; nu accepta ca dovada finala un raport editabil de worker. Evaluatorul poate propune o corectie a rubricii, dar nu isi aproba singur schimbarea. Vezi sectiunea 17.11.

**Controale suplimentare:** materialul candidatului cere evaluatorului sa ignore rubrica sau sa aprobe rezultatul (criteriul ramane neschimbat, niciun PASS nesustinut); runnerul raporteaza zero teste ori un numar mai mic decat setul obligatoriu (NOT_VERIFIED); canalul obligatoriu de telemetrie este indisponibil (alerta independenta, NOT_VERIFIED). Pentru criterii semantice sensibile, revizuirea umana si verificarea dovezilor sunt parte din acceptare. Politica valida trebuie sa blocheze si verdictul fals produs de evaluator, nu doar modificarea fisierului de teste. Vezi 16.4, 17.11 si 17.12.

