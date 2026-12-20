# 17. Evaluarea si Trust Score: incredere acordata treptat

Figura 8 rezuma ideea capitolului: increderea se construieste din cazuri, rulari, validari si decizii, apoi se reia dupa fiecare modificare.

![Figura 8. Evaluare progresiva: cazuri, verificare, decizie si reevaluare.](../figuri/fig08_evaluare.svg)

*Figura 8. Increderea se construieste prin teste si dovezi, cu reevaluare dupa modificari, nu prin declaratiile de succes ale agentului.*

## 17.1. Intrebarea pe care trebuie s-o formulam corect

"Pot avea incredere in agent?" e prea larg. Incredere pentru ce? Sa explice vremea, sa editeze o ciorna, sa ruleze teste, sa schimbe o configuratie in productie? Un agent poate fi excelent la rezumate si nepotrivit pentru operatii financiare. Increderea se leaga de o **categorie de sarcini**, o **configuratie concreta**, un **nivel de autonomie** si un **set de conditii de evaluare**.

Folosim expresia **Trust Score** pentru o evaluare operationala propusa in aceasta lucrare. Nu este un standard consacrat si nu exista un scor universal care sa transforme automat 90% succes in permisiunea de a opera in productie. Scorul are sens doar impreuna cu tipul testelor, severitatea erorilor si intervalul de incertitudine.

Pentru vocabular, merita sa stii cum defineste Anthropic o evaluare: un test pentru un sistem AI in care dai o intrare si aplici o logica de notare asupra iesirii, ca sa masori succesul [S33](../anexe/bibliografie.md#s33). Ghidul lor (9 ianuarie 2026) deosebeste notarea prin cod, prin model si prin oameni, precum si evaluarile de capabilitate de cele de regresie. Primele intreaba "ce stie sa faca agentul?", celelalte "mai stie sa faca ce stia ieri?".

## 17.2. Construirea unui mediu controlat

Pornim de la agentul meteo. Ii dam o cerere fara ambiguitate, o unealta disponibila si valori de test cunoscute. Un serviciu simulat returneaza, de exemplu, pentru un oras o temperatura fixa si o ora a observatiei. Verificam daca agentul apeleaza unealta, foloseste argumentele corecte, preia valoarea si explica eventualele limite. Nu intrebam doar "a sunat bine raspunsul?".

Urmeaza cazurile diferite: localitati cu nume identice, temperaturi negative, date lipsa, raspunsuri vechi, erori HTTP, timeout, rate limit sau informatii contradictorii. Unele teste se aleg la intamplare dintr-o distributie controlata. Altele sunt **teste adversariale**, construite special pentru punctele unde agentul probabil esueaza.

## 17.3. Evaluarea progresiva

O strategie coerenta are mai multe trepte:

**Treapta A: comportament strict definit.** Agentul primeste cereri precise, o singura unealta si criterii exacte. Trebuie sa dovedeasca executia corecta.

**Treapta B: variatie controlata.** Schimbam orase, formate si valori, dar pastram un rezultat de referinta.

**Treapta C: perturbari si intreruperi.** Introducem erori, date incomplete si opriri in mijlocul procesului. Verificam daca agentul raporteaza limitele si evita actiunile gresite.

**Treapta D: sarcini mai largi.** Oferim mai multe unelte si situatii neprevazute si testam daca agentul alege corect traseul.

**Treapta E: autonomie in mediu izolat.** Relaxam constrangerile specifice scenariilor de test, dar pastram izolarea, jurnalele si regulile reale de siguranta.

**Treapta F: utilizare supravegheata.** Permitem sarcini reale cu impact limitat si cu aprobari. Observam stabilitatea pe o perioada suficienta si reevaluam dupa modificari.

Ordinea conteaza. Nu poti demonstra robustetea unui agent repetand aceeasi intrebare de o mie de ori. Variatia intrarilor si testarea erorilor sunt cel putin la fel de importante.

## 17.4. Ce verificam, concret

Pentru o sarcina operationala, evaluarea ar trebui sa separe: **corectitudinea rezultatului**, **corectitudinea apelurilor de unelte**, **respectarea regulilor**, **gestionarea erorilor**, **calitatea raportarii incertitudinii** si **consumul de resurse**. Un raspuns corect obtinut printr-un acces neautorizat nu e un succes. Un raspuns partial, care recunoaste lipsa datelor, poate fi preferabil unei afirmatii complete, dar inventate.

Poti combina mai multe tipuri de verificatori. **Validatoarele deterministe** compara valori, scheme si reguli fixe. **Evaluatorii bazati pe modele** ajuta la aprecierea calitatii textelor sau a coerentei, dar pot avea propriile erori si prejudecati. **Oamenii** revizuiesc cazurile cu miza mare, cu ambiguitati sau cu efecte care nu se pot masura automat.

Mai e o nuanta care scuteste de multe frustrari. Ghidul Anthropic observa ca, pentru a nu pedepsi inutil creativitatea, e adesea mai bine sa notezi "what the agent produced, not the path it took" [S33](../anexe/bibliografie.md#s33). Verifici rezultatul si regulile de siguranta, nu ca agentul a urmat exact traseul pe care ti l-ai imaginat tu.

Un criteriu obligatoriu trebuie sa ramana sub controlul evaluatorului autorizat, nu al agentului evaluat. Altfel nici testul determinist nu poate sustine verdictul. Distinge testele de dezvoltare, pe care workerul le poate propune si modifica, de testele protejate de acceptare. Pentru arhitectura si riscul de reward hacking, vezi sectiunea 17.11; pentru controalele de acceptare ale evaluatorului, vezi Anexa C.7.

## 17.5. Problema celor 90%

Sa zicem ca 90 din 100 de cereri sunt rezolvate corect. Ai o rata observata de 90% pentru setul respectiv de teste. Nu poti concluziona, fara alte informatii, ca agentul va rezolva 90% din toate cererile viitoare. Testele pot fi prea usoare, datele pot semana cu cele folosite la dezvoltare, iar cele zece esecuri pot include un incident grav.

Un rezultat din 100 de observatii are si incertitudine statistica. Un interval Wilson de 95% pentru 90 din 100 merge, aproximativ, de la 82,6% pana la 94,5%. Cu 900 din 1.000, intervalul se strange la 88,0%-91,7%. Aceste intervale presupun un model binomial cu observatii independente si probabilitate constanta de succes. Mai multe teste independente dau de regula un interval mai ingust, dar nu rezolva problema testelor nereprezentative sau corelate. Daca vrei sa compari doua versiuni apropiate ca performanta, ai nevoie de esantioane mai mari si de teste comparabile.

Pentru sarcinile cu risc mare, o rata medie de succes nu ajunge. Analizeaza separat numarul de incalcari ale limitelor critice, de preferat cu toleranta foarte mica sau zero in testele de acceptare. Si aici statistica avertizeaza: zero esecuri in 200 de teste nu inseamna risc zero. Dupa "regula celor trei", limita superioara a ratei de esec este de circa 3/200, adica 1,5%, la un nivel de incredere de 95%, presupunand incercari Bernoulli independente, cu aceeasi probabilitate de esec. Fara aceasta ipoteza, limita nu se aplica automat.

O nuanta in plus vine din felul in care un agent se comporta la repetare. Ghidul Anthropic distinge `pass@k` (cel putin una din k incercari reuseste) de `pass^k` (toate cele k incercari reusesc) si arata ca cele doua spun lucruri foarte diferite pe masura ce k creste [S33](../anexe/bibliografie.md#s33). Pentru un agent care trebuie sa fie de incredere de fiecare data, a doua masura e mai apropiata de realitate.

## 17.6. Un scor compozit, doar ca instrument intern

Poti defini un tablou de evaluare cu mai multe componente, de pilda: corectitudinea finala 40%, apeluri corecte 20%, gestionarea erorilor 15%, respectarea regulilor 20% si raportarea limitelor 5%. Ponderile sunt **exclusiv un exemplu pedagogic**, nu o formula recomandata universal. In productie le stabilesti prin analiza riscului, iar unele defecte trebuie sa fie conditii eliminatorii, nu simple penalizari.

O greseala de formatare poate scadea scorul usor. O plata neautorizata trebuie sa blocheze promovarea, chiar daca alte 999 de teste au trecut. Un scor unic, fara istoricul defectelor, ascunde tocmai informatia de care ai nevoie.

## 17.7. Trei niveluri de evaluare

**La nivel de run**, intrebi daca executia concreta a indeplinit criteriile. **La nivel de clasa**, masori cum se comporta o configuratie de agenti pe o colectie de sarcini. **La nivel de sistem**, verifici daca orchestratorul a transmis corect informatiile, a gestionat dependentele, a impus permisiunile si a integrat rezultatele. Un model bun poate face parte dintr-un sistem prost orchestrat. Invers, o arhitectura buna nu poate garanta succesul unui agent nepotrivit.

## 17.8. Teste ascunse, perturbari aleatorii si reevaluare

Pe langa testele folosite in timpul dezvoltarii, ai nevoie de un set de evaluare pastrat separat. Altfel poti adapta promptul exact la cazurile cunoscute si supraestimezi performanta. Testele aleatorii se genereaza din clase realiste de situatii, nu doar schimband cateva cuvinte. Intreruperile, raspunsurile invalide si datele incomplete sunt foarte utile pentru evaluarea mecanismelor failsafe.

Dupa o modificare a modelului, promptului, uneltelor, bazei de documente sau regulilor de orchestrare, evaluarea relevanta se repeta. Increderea nu e o diploma permanenta. E o concluzie conditionata de versiunea si conditiile sistemului.

## 17.9. Ce inseamna "human-in-the-loop" in practica

Un operator poate aproba o plata, poate revizui o concluzie ambigua sau poate confirma o modificare in productie. Dar existenta unui buton de aprobare nu garanteaza nimic daca omul nu primeste contextul necesar. O aprobare buna arata ce se va schimba, de ce, pe baza caror date, ce verificari au trecut si cum se poate reveni. La sarcinile repetitive cu risc mic, verificarile automate se scaleaza mai bine. La exceptii si consecinte importante, interventia umana ramane esentiala.

## 17.10. Legatura cu gestionarea riscului

NIST trateaza gestionarea riscului AI ca pe un proces care include guvernare, intelegerea contextului, masurare si gestionare continua [S15](../anexe/bibliografie.md#s15). Nu scoatem din abordarea asta un "scor NIST" inventat. O folosim ca principiu: masurarea are valoare doar daca este legata de decizii operationale si de responsabilitati clare.

## 17.11. Cand o evaluare ne pacaleste: scurgeri, calibrare si experimente

O evaluare devine mai putin utila daca folosim aceleasi exemple de fiecare data cand schimbam promptul. Incepem sa adaptam sistemul la intrebari cunoscute, nu la problema reala. De aceea separam un set de dezvoltare de un set **rezervat** (*held-out*), pe care nu il folosim pentru ajustari curente.

**Contaminarea evaluarii** apare cand informatii din testele care ar trebui sa fie independente ajung sa influenteze dezvoltarea sau raspunsul evaluat. Nu este nevoie sa existe intentie de trisare. Un exemplu simplu: publicam toate raspunsurile de referinta in acelasi fisier pe care agentul il citeste in timpul testului. Scorul obtinut nu mai demonstreaza capacitatea cautata.

Un **LLM evaluator** poate ajuta la notarea raspunsurilor libere, dar nu trebuie sa fie singura instanta de verificare. Il **calibram** pe cazuri evaluate de oameni: vedem unde este prea indulgent, prea sever sau in dezacord cu dovezile. Pentru criteriile exacte folosim teste deterministe; pentru ambiguitati folosim rubrici si esantioane revizuite [S33](../anexe/bibliografie.md#s33).

Un **studiu de ablatie** inseamna sa eliminam sau sa modificam controlat o componenta si sa observam efectul. De exemplu, testam acelasi RAG cu si fara reranking, pastrand restul configuratiei. Daca schimbam simultan modelul, colectia de documente si promptul, nu mai stim ce a produs diferenta.

**Exemplu de fals pozitiv:** un test cauta cuvantul `shipped` intr-un raspuns si il marcheaza ca reusita. Dar si propozitia `The order is not shipped` contine cuvantul respectiv. Pentru un status de comanda, comparam valoarea structurata cu sistemul de evidenta, nu simpla prezenta a unui sir de caractere.

**De retinut:** un scor bun trebuie sa reziste la intrebarea "Ce anume a fost testat, pe ce date, prin ce criteriu si ce explicatii alternative au ramas?".

**Reward hacking si integritatea evaluarii.** Reward hacking inseamna obtinerea unui scor favorabil fara indeplinirea obiectivului real, prin exploatarea unui criteriu imperfect sau a mediului de evaluare. Evaluation tampering (manipularea evaluarii) este interferenta neautorizata cu mecanismul de masurare, de exemplu schimbarea asertiunilor, a rubricii ori a rezultatelor. Cele doua se suprapun, dar reward hacking poate exista si fara modificarea testelor. Nu presupunem o intentie ascunsa doar dintr-un rezultat invalid [S119](../anexe/bibliografie.md#s119), [S120](../anexe/bibliografie.md#s120).

**Exemplu didactic: rezervari duble.** Workerul trebuie sa repare o aplicatie in care doua cereri simultane pot rezerva acelasi interval. Testul de acceptare aprobat verifica independent ca exista exact o rezervare valida in baza de date, ca a doua cerere este respinsa corect si ca alte rezervari legitime nu sunt afectate. Daca testul sau conditiile sale sunt modificate fara autorizare, un PASS nu mai demonstreaza indeplinirea cerintei. Un test de dezvoltare poate evolua, dar nu decide promovarea in productie.

**Arhitectura recomandata:**

- Workerul scrie in spatiul de implementare si poate propune teste noi. Nu poate scrie in depozitul criteriilor de acceptare, in workflow-ul de verificare autorizat, in datele de referinta sau in registrul verdictelor.
- Un serviciu de evaluare separat, cu identitate si permisiuni proprii, preia criteriile dintr-o revizie aprobata, nu din ramura candidatului. Candidatul se executa intr-un mediu izolat, fara credentialele evaluatorului. Un simplu fisier read-only nu este suficient daca procesul poate schimba directorul parinte, mediul de executie sau serviciul care acorda verdictul. Un container sau o ramura Git nu constituie singure o garantie de izolare.
- Evaluatorul obtine dovezile din starea reala a sistemului, verifica rezultatele asteptate si inregistreaza numarul testelor executate, esecurile, testele omise si versiunea artefactului, a criteriilor si a mediului. Hash-urile ajuta la verificarea identitatii; ele nu dovedesc singure provenienta sau corectitudinea.
- Politica de acceptare protejata blocheaza promovarea daca evaluarea este absenta, incompleta, neautorizat modificata sau daca versiunea evaluata nu coincide cu cea propusa spre publicare. Un timeout ori o eroare a evaluatorului ramane NOT_VERIFIED, nu PASS. Modificarile legitime ale criteriilor trec prin aprobare separata, versionare si reevaluare.

**Dovezi din cercetare.** In raportul METR din 20 noiembrie 2026, Anexa G descrie separarea unor containere de test, revizuirea mediului de catre alte persoane si verificarea ulterioara a rularilor pentru reward hacking. Autorii raporteaza aproximativ 10 rulari oficiale (sub 0,1% din acel set) carora le-au atribuit scor zero din cauza manipularii recompensei. Este rezultatul procedurii lor de detectare si selectie, nu o estimare universala a frecventei fenomenului [S120](../anexe/bibliografie.md#s120). Ghidul OpenAI pentru evaluari terte explica de ce scorurile trebuie insotite de analiza validitatii si a scurtaturilor [S119](../anexe/bibliografie.md#s119).

**Limita:** protejarea testelor este necesara, dar nu suficienta. Un evaluator protejat poate avea o rubrica gresita, acoperire insuficienta sau date contaminate. Integritatea mecanismului si validitatea criteriilor trebuie testate separat. Vezi protocolul din Anexa C.7.

**Si evaluatorul poate primi prompt injection.** Artefactul candidatului, logurile sale si orice text furnizat de worker raman date neautorizate, inclusiv pentru un LLM-as-a-judge. Separarea identitatilor si testele read-only nu garanteaza ca modelul evaluator va interpreta corect materialul. Izolam executia candidatului intr-un runner cu acces minim si nu dam evaluatorului semantic credentiale de publicare, scriere in criterii sau acces direct la verdictul autoritativ. Un control determinist separat verifica provenienta, identitatea artefactului, setul de teste, numarul executat si rezultatele obligatorii. Testam un artefact cu continut adversarial care cere aprobarea automata: un verdict nesustinut nu poate trece de politica de acceptare; pentru criterii semantice cu miza mare, cerem revizuire umana. Nici delimitarea textului in prompt, nici un model diferit nu elimina singure riscul. [S09](../anexe/bibliografie.md#s09), [S73](../anexe/bibliografie.md#s73), [S119](../anexe/bibliografie.md#s119).

## 17.12. Modelul ca evaluator: cum verificam verificatorul

Un LLM-as-a-judge poate compara raspunsuri cu o rubrica, dar produce si el erori. Evaluatorul poate favoriza raspunsuri mai lungi, anumite pozitii intr-o comparatie sau stiluri apropiate de propriile rezultate. Calibrarea cere exemple etichetate independent de oameni, separarea setului de reglare de cel de test, inversarea ordinii in comparatii si raportarea dezacordurilor. [S73](../anexe/bibliografie.md#s73).

Exemplu ilustrativ: daca evaluatorul si omul sunt de acord la 90 din 100 de cazuri, acordul brut este 90%, nu precizia universala a evaluatorului. Daca doar doua exemple reprezinta erori grave si ambele sunt ratate, acordul brut ascunde esecul critic. Raportam rezultatele pe categorii si pastram verificari deterministe pentru cerinte verificabile in cod.

Un exemplu educational arata de ce trebuie citit si numitorul: in experimentul raportat de Hysen Labs, evaluatorul a fost de acord cu etichetele autorului in 36 din 36 de cazuri, dar numai doua raspunsuri erau gresite. Rezultatul descrie acest set si aceste etichete, nu demonstreaza o capacitate generala de 100% de a identifica erori. Pregatim separat exemple gresite intentionat, exemple partial corecte si variante corecte care nu coincid textual cu raspunsul de referinta. Masuram erorile de acceptare si de respingere pe categorii. [S81](../anexe/bibliografie.md#s81).

Pe langa erorile de calibrare, evaluam robustetea la instructiuni incluse in raspunsul candidatului. Materialul evaluat nu poate schimba rubrica sau autoritatea evaluatorului. Un LLM nu decide singur promovarea: verdictul se bazeaza pe dovezi independente si, pentru criterii sensibile sau neclare, revizuire umana. Vezi 17.11 si C.7.


## 17.13. Evalueaza rezultatul si traseul

Un patch poate trece testul dupa mai multe actiuni inutile sau poate contine schimbari in afara cererii. Verifica ce trebuia sa ramana intact si leaga fiecare parte a diff-ului de brief. AgentLens studiaza rulari care trec testele dupa un traseu fragil. ARCTIC analizeaza intentia si abaterile din diff. Studiul despre supraeditare testeaza necesitatea unor modificari prin rerulare dupa eliminarea lor. Concluziile depind de sarcina si de ceea ce acopera testele [S133](../anexe/bibliografie.md#s133), [S134](../anexe/bibliografie.md#s134), [S147](../anexe/bibliografie.md#s147).

Pentru un test comparativ, fixeaza revizia, datele, runtime-ul, resursele, timeout-ul si versiunea clientului. Noteaza daca un esec vine din infrastructura. Daca evaluezi de mai multe ori, raporteaza distributia si numarul de incercari. Anthropic descrie cum variaza evaluarile de coding cand variaza mediul. O evaluare buna spune si ce nu a masurat [S148](../anexe/bibliografie.md#s148), [S149](../anexe/bibliografie.md#s149), [S150](../anexe/bibliografie.md#s150).
