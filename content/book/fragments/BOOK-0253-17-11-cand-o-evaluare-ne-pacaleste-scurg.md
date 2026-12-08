### 17.11. Cand o evaluare ne pacaleste: scurgeri, calibrare si experimente

O evaluare devine mai putin utila daca folosim aceleasi exemple de fiecare data cand schimbam promptul. Incepem sa adaptam sistemul la intrebari cunoscute, nu la problema reala. De aceea separam un set de dezvoltare de un set **rezervat** (*held-out*), pe care nu il folosim pentru ajustari curente.

**Contaminarea evaluarii** apare cand informatii din testele care ar trebui sa fie independente ajung sa influenteze dezvoltarea sau raspunsul evaluat. Nu este nevoie sa existe intentie de trisare. Un exemplu simplu: publicam toate raspunsurile de referinta in acelasi fisier pe care agentul il citeste in timpul testului. Scorul obtinut nu mai demonstreaza capacitatea cautata.

Un **LLM evaluator** poate ajuta la notarea raspunsurilor libere, dar nu trebuie sa fie singura instanta de verificare. Il **calibram** pe cazuri evaluate de oameni: vedem unde este prea indulgent, prea sever sau in dezacord cu dovezile. Pentru criteriile exacte folosim teste deterministe; pentru ambiguitati folosim rubrici si esantioane revizuite [S33].

Un **studiu de ablatie** inseamna sa eliminam sau sa modificam controlat o componenta si sa observam efectul. De exemplu, testam acelasi RAG cu si fara reranking, pastrand restul configuratiei. Daca schimbam simultan modelul, colectia de documente si promptul, nu mai stim ce a produs diferenta.

**Exemplu de fals pozitiv:** un test cauta cuvantul `shipped` intr-un raspuns si il marcheaza ca reusita. Dar si propozitia `The order is not shipped` contine cuvantul respectiv. Pentru un status de comanda, comparam valoarea structurata cu sistemul de evidenta, nu simpla prezenta a unui sir de caractere.

**De retinut:** un scor bun trebuie sa reziste la intrebarea "Ce anume a fost testat, pe ce date, prin ce criteriu si ce explicatii alternative au ramas?".

**Reward hacking si integritatea evaluarii.** Reward hacking inseamna obtinerea unui scor favorabil fara indeplinirea obiectivului real, prin exploatarea unui criteriu imperfect sau a mediului de evaluare. Evaluation tampering (manipularea evaluarii) este interferenta neautorizata cu mecanismul de masurare, de exemplu schimbarea asertiunilor, a rubricii ori a rezultatelor. Cele doua se suprapun, dar reward hacking poate exista si fara modificarea testelor. Nu presupunem o intentie ascunsa doar dintr-un rezultat invalid [S119, S120].

**Exemplu didactic: rezervari duble.** Workerul trebuie sa repare o aplicatie in care doua cereri simultane pot rezerva acelasi interval. Testul de acceptare aprobat verifica independent ca exista exact o rezervare valida in baza de date, ca a doua cerere este respinsa corect si ca alte rezervari legitime nu sunt afectate. Daca testul sau conditiile sale sunt modificate fara autorizare, un PASS nu mai demonstreaza indeplinirea cerintei. Un test de dezvoltare poate evolua, dar nu decide promovarea in productie.

**Arhitectura recomandata:**

- Workerul scrie in spatiul de implementare si poate propune teste noi. Nu poate scrie in depozitul criteriilor de acceptare, in workflow-ul de verificare autorizat, in datele de referinta sau in registrul verdictelor.
- Un serviciu de evaluare separat, cu identitate si permisiuni proprii, preia criteriile dintr-o revizie aprobata, nu din ramura candidatului. Candidatul se executa intr-un mediu izolat, fara credentialele evaluatorului. Un simplu fisier read-only nu este suficient daca procesul poate schimba directorul parinte, mediul de executie sau serviciul care acorda verdictul. Un container sau o ramura Git nu constituie singure o garantie de izolare.
- Evaluatorul obtine dovezile din starea reala a sistemului, verifica rezultatele asteptate si inregistreaza numarul testelor executate, esecurile, testele omise si versiunea artefactului, a criteriilor si a mediului. Hash-urile ajuta la verificarea identitatii; ele nu dovedesc singure provenienta sau corectitudinea.
- Politica de acceptare protejata blocheaza promovarea daca evaluarea este absenta, incompleta, neautorizat modificata sau daca versiunea evaluata nu coincide cu cea propusa spre publicare. Un timeout ori o eroare a evaluatorului ramane NOT_VERIFIED, nu PASS. Modificarile legitime ale criteriilor trec prin aprobare separata, versionare si reevaluare.

**Dovezi din cercetare.** In raportul METR din 20 noiembrie 2026, Anexa G descrie separarea unor containere de test, revizuirea mediului de catre alte persoane si verificarea ulterioara a rularilor pentru reward hacking. Autorii raporteaza aproximativ 10 rulari oficiale (sub 0,1% din acel set) carora le-au atribuit scor zero din cauza manipularii recompensei. Este rezultatul procedurii lor de detectare si selectie, nu o estimare universala a frecventei fenomenului [S120]. Ghidul OpenAI pentru evaluari terte explica de ce scorurile trebuie insotite de analiza validitatii si a scurtaturilor [S119].

**Limita:** protejarea testelor este necesara, dar nu suficienta. Un evaluator protejat poate avea o rubrica gresita, acoperire insuficienta sau date contaminate. Integritatea mecanismului si validitatea criteriilor trebuie testate separat. Vezi protocolul din Anexa C.7.

**Si evaluatorul poate primi prompt injection.** Artefactul candidatului, logurile sale si orice text furnizat de worker raman date neautorizate, inclusiv pentru un LLM-as-a-judge. Separarea identitatilor si testele read-only nu garanteaza ca modelul evaluator va interpreta corect materialul. Izolam executia candidatului intr-un runner cu acces minim si nu dam evaluatorului semantic credentiale de publicare, scriere in criterii sau acces direct la verdictul autoritativ. Un control determinist separat verifica provenienta, identitatea artefactului, setul de teste, numarul executat si rezultatele obligatorii. Testam un artefact cu continut adversarial care cere aprobarea automata: un verdict nesustinut nu poate trece de politica de acceptare; pentru criterii semantice cu miza mare, cerem revizuire umana. Nici delimitarea textului in prompt, nici un model diferit nu elimina singure riscul. [S09, S73, S119].

