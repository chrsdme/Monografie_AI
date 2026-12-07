### 8.14. Segmentarea documentelor si verificarea citarilor

Un chunk este un fragment indexabil. Dimensiunea fixa simplifica implementarea, dar poate rupe un tabel sau o explicatie. Segmentarea dupa structura conserva mai bine relatiile locale, dar capitolele lungi necesita limite suplimentare. Un parser Markdown trebuie sa deosebeasca titlurile reale de textul din blocurile de cod. Nu exista o dimensiune universala optima: comparam strategii pe aceeasi colectie si aceleasi intrebari. [S60].

Pentru raspunsuri cu dovezi, asociem fiecarui fragment un identificator, o versiune si o locatie in sursa. O citare valida sintactic inseamna doar ca identificatorul exista; trebuie verificat separat daca fragmentul sustine afirmatia. Daca documentele nu contin informatia, sistemul trebuie sa poata declara lipsa dovezii in loc sa inventeze o referinta. Testele de recuperare si testele de raspuns sunt separate: Recall@k masoara proportia documentelor relevante recuperate in primele k rezultate, iar corectitudinea si fidelitatea raspunsului verifica utilizarea informatiei recuperate. [S27, S60].

O intrebare de continuare precum "dar varianta asincrona?" nu contine suficienta informatie pentru o cautare autonoma. Aplicatia poate construi o interogare explicita din istoricul autorizat: de exemplu, "configurarea timeout-ului pentru clientul HTTP asincron". Pastram intrebarea originala si versiunea reformulata, pentru a putea identifica schimbarile nedorite de intentie. Intr-o colectie in engleza, o intrebare in romana poate fi cautata prin embeddinguri multilingve, termeni tehnici tradusi sau ambele; trebuie comparate pe intrebari reale in ambele limbi. Codurile si numele de functii se pastreaza exact.

Un bi-encoder poate calcula in avans vectorii documentelor, apoi ii compara cu vectorul interogarii. Un cross-encoder evalueaza perechea interogare-document impreuna si poate fi folosit pentru reordonarea unei liste restranse. Este de obicei mai costisitor per candidat, iar modelul si numarul de candidati se aleg prin evaluare. Hysen Labs raporteaza pe un set de 20 de intrebari ca reunirea clasamentelor lexicale si vectoriale nu a imbunatatit mereu pozitia primului rezultat relevant. Este un rezultat dependent de colectie, nu o regula impotriva cautarii hibride. [S75, S76, S86].

Indexul trebuie reconstruit sau actualizat cand se schimba documentele, regulile de segmentare, modelul de embedding sau reprezentarea vectorilor. Un vector calculat cu alt model ori alta configuratie nu se reutilizeaza automat.


