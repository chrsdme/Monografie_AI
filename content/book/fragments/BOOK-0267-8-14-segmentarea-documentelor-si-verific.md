### 8.14. Segmentarea documentelor si verificarea citarilor

Un chunk este un fragment indexabil. Dimensiunea fixa simplifica implementarea, dar poate rupe un tabel sau o explicatie. Segmentarea dupa structura conserva mai bine relatiile locale, dar capitolele lungi necesita limite suplimentare. Un parser Markdown trebuie sa deosebeasca titlurile reale de textul din blocurile de cod. Nu exista o dimensiune universala optima: comparam strategii pe aceeasi colectie si aceleasi intrebari. [S60].

Pentru raspunsuri cu dovezi, asociem fiecarui fragment un identificator, o versiune si o locatie in sursa. O citare valida sintactic inseamna doar ca identificatorul exista; trebuie verificat separat daca fragmentul sustine afirmatia. Daca documentele nu contin informatia, sistemul trebuie sa poata declara lipsa dovezii in loc sa inventeze o referinta. Testele de recuperare si testele de raspuns sunt separate: Recall@k masoara proportia documentelor relevante recuperate in primele k rezultate, iar corectitudinea si fidelitatea raspunsului verifica utilizarea informatiei recuperate. [S27, S60].


