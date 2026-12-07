### 21.11. Studiu de caz H: un asistent pentru documentatia software, in patru etape

Un curs public Hysen Labs prezinta un asistent numit RepoBot, construit incremental pentru intrebari despre biblioteca HTTPX. Il folosim ca exemplu educational, nu ca produs recomandat sau benchmark independent. Autorul raporteaza teste efectuate in septembrie 2026, cu un numar limitat de intrebari si configuratii de model. [S76, S80, S83, S92].

| Etapa | Ce adaugam | Ce verificam inainte de a continua |
|---|---|---|
| 1. Conversatie | Interfata CLI, istoric, streaming, retry si contorizare | Raspunsuri cunoscute, inclusiv intrebari fara raspuns sigur |
| 2. Recuperare | Documentatie versionata, index, cautare si citatii | Recuperarea si fidelitatea, masurate separat |
| 3. Agent | Acces de citire la codul sursa si selectie de unelte | Provenienta, limita de pasi, comportamentul cand lipsesc dovezile |
| 4. Serviciu | API web, validare, telemetrie, filtre de intrare si iesire | Teste de regresie, securitate, izolare, autentificare si buget |

O intrebare despre o functie poate avea un raspuns in documentatie, in codul sursa sau doar intr-un test executat pe versiunea concreta. Documentatia si codul trebuie sa corespunda aceleiasi versiuni. Daca raspunsul este dedus din implementare, indicam fisierul, revizia si, unde este cazul, liniile; nu tratam o inferenta despre comportament drept test executat.

Exercitiu: pregateste un set de intrebari despre un proiect mic pe care il cunosti. Include intrebari de documentatie, comportamente care trebuie verificate in cod, informatii inexistente si solicitari care depasesc permisiunile. Pastreaza acelasi set de regresie intre etape, dar rezerva si cazuri noi. Pentru fiecare etapa raporteaza corectitudinea, sursele, costul, latenta si esecurile. Nu adauga autonomie numai fiindca framework-ul o permite.

