### 13.4. Ce inseamna independenta verificarii

Doua sesiuni separate nu produc o independenta perfecta. Daca folosesti acelasi model si aceleasi presupuneri, evaluatorul poate rata acelasi defect. O evaluare mai puternica adauga **oracole independente**: comparatii numerice implementate in cod, validarea schemelor, testele proiectului, date de referinta si inspectie umana pentru lucrurile greu de masurat automat.

De exemplu, un validator Python poate confirma fara echivoc ca pentru `total=50` functia returneaza un cost de transport pozitiv. Modelul de QA poate descoperi cazul relevant, dar verdictul numeric il da programul de test.

**Independenta operationala si integritatea evaluarii sunt lucruri distincte.** Un QA separat, chiar daca foloseste alt model, nu este un verificator independent in sens operational daca workerul poate modifica asertiunile, datele de referinta, configuratia de notare sau dovezile. Testele de dezvoltare pot fi editabile; testele obligatorii de acceptare trebuie controlate de o identitate separata, cu reguli de acces impuse de sistem. Un rezultat PASS este valid numai fata de criteriile aprobate, versiunea exacta a artefactului si o executie a carui integritate poate fi demonstrata. Vezi sectiunea 17.11 si Anexa C.7.

