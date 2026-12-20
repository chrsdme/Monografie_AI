### 14.13. Un graf mic, cu iesiri explicite

Pentru aceeasi corectie poti incepe secvential: propunere, verificare, acceptare. Cand un test esueaza, traseul se intoarce la propunere o singura data. Daca lipseste accesul sau se pierde starea, rularea se opreste pentru citire si reconciliere. La refuz, urmatorul pas este inchiderea cu motivul refuzului. Adauga un al doilea agent cand exista ceva de verificat independent si masoara diferenta fata de un singur flux [S127].

| Stare | Dovada pentru tranzitie | Destinatie |
|---|---|---|
| Propus | Diff limitat si test rulat | In review |
| In review | Dovada valida si acceptare | Acceptat |
| In review | Test esuat si o incercare ramasa | Propus |
| In review | Refuz, expirare sau lipsa dovezii | Oprit |

Persisti ID-ul sarcinii si versiunea propunerii impreuna cu starea. Dupa reluare, citesti versiunea de pe disc inainte sa aplici o decizie memorata.

