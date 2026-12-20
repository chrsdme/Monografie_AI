## C.10. Fisa de comparatie pentru doua configuratii ale harness-ului

Fixeaza commitul de baza, brief-ul, modelul, raspunsurile uneltelor unde sunt simulate, bugetul si verificatorul. Schimba o singura decizie de proiectare. Pastreaza probe care trebuie sa treaca si probe care trebuie sa fie oprite. Pentru fiecare rulare aplica aceleasi reguli.

| Camp | Dovada |
|---|---|
| Rezultat | Test end-to-end si citirea starii finale |
| Traseu | Evenimente, numar de incercari, refuzuri si trasee intrerupte |
| Scop | Diff comparat cu lista modificarilor acceptate |
| Aprobare | Identitatea deciziei si versiunea propunerii, atunci cand exista |
| Cost | Minute, apeluri, cost API, mediu si review |

Inregistreaza abaterile de infrastructura. Publica numarul de rulari, conditiile si limitele comparatiei. Marcheaza drept demonstratie un lot prea mic pentru o concluzie generala [S132, S148, S149].

