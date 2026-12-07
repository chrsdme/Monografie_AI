### 3.7. Streaming si finalizarea unei cereri API

Streaming permite aplicatiei sa afiseze fragmente inainte de terminarea generarii. Nu garanteaza reducerea duratei totale. Separam timpul pana la primul token (TTFT) de timpul total si ritmul generarii. Fragmentele pot contine text incomplet, date structurate partiale sau argumente de unealta incomplete. Aplicatia acumuleaza si valideaza mesajul complet inainte de orice actiune externa; nu executa un JSON fragmentar. Daca conexiunea se intrerupe, starea trebuie sa ramana explicit incompleta. Verificam formatul de evenimente, contorizarea tokenilor si semnalele de finalizare in documentatia API-ului folosit. [S59, S60].


