### 18.5. Guardrails: ce sunt si ce nu sunt

**Guardrails** sunt controale care valideaza si restrictioneaza intrarile, iesirile sau actiunile. Pot fi filtre de continut, validarea schemelor, limite de buget, aprobari, liste de unelte si reguli deterministe. Nu sunt neaparat "un al doilea model care spune da sau nu". Un guardrail bun pentru stergerea unui fisier poate fi pur si simplu o regula imposibil de ocolit in API-ul sistemului de fisiere.

Unele guardrails doar avertizeaza, altele blocheaza executia. Trebuie sa stii exact ce efect au. Daca o regula spune "cere aprobare", verifica ca unealta sa nu ruleze pana cand aprobarea nu e inregistrata in sistem.

Filtrele de iesire sunt mai dificile in streaming. Daca o valoare sensibila este impartita intre doua fragmente, verificarea fiecarui fragment separat o poate rata. Putem valida iesirea inainte de publicare sau retine portiuni suficient de mari pentru regulile de detectie, cu o limita de memorie si timeout. Nici filtrarea pe randuri, nici expresiile regulate nu garanteaza identificarea tuturor secretelor; nu folosim date sensibile in context daca nu sunt necesare si autorizate. [S82].

Intr-un serviciu web, browserul nu trebuie sa poata decide ce mesaje au rol de sistem ori ce rezultate de unealta sunt autentice. Aplicatia serverului reconstruieste mesajele privilegiate si valideaza rolurile, lungimile si identitatea sesiunii. Clasificatorul de intentie poate respinge cereri in afara domeniului, dar autorizarea actiunilor ramane separata. Un demo local cu un filtru de intrare si unul de iesire nu este automat pregatit pentru internet: sunt necesare autentificare, limite de consum, izolare si verificari de securitate. [S83, S09].

