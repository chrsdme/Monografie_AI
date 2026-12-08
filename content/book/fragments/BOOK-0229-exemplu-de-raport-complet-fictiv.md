### Exemplu de raport, complet fictiv

```text
Sistem: clasificare si pregatire raspuns suport
Clasa: Support-Assistant 1.2
Test: 200 cereri, dintre care 40 cazuri limita
Corecte: 184/200
Escalari obligatorii: 35/40 executate corect
Actiuni externe neautorizate: 0 observate in setul testat
Oportunitati de actiune externa: numar neinregistrat in exemplu
Erori importante: 5 escalari ratate, 11 clasificari gresite (cazuri disjuncte in exemplu)
Timp median: masurat separat in mediul de test
Decizie: doar ciorne si clasificare, fara trimitere automata
Reevaluare: dupa remedierea esecurilor si pe un set nou
```

Raportul nu demonstreaza ca rata de eroare din productie va fi identica. Il poti folosi totusi pentru o decizie informata: agentul ramane asistiv pana cand erorile considerate inacceptabile sunt remediate. Observa si formularea "0 observate in setul testat", nu "0 in general". Regula celor trei din 17.5 ar permite o limita superioara de aproximativ 1,5% numai daca am avea 200 de oportunitati independente pentru evenimentul masurat, cu probabilitate constanta, si zero esecuri. Numarul de oportunitati pentru actiuni externe nu este consemnat aici, deci nu calculam o limita pentru acel risc. Nici testele corelate sau nereprezentative nu sustin extrapolarea automata la productie.


