### 19.7. Cand avem voie sa reincercam o operatie

Un retry pare simplu: "daca nu merge, incearca din nou". In realitate, trebuie sa intelegem **de ce** a esuat si **daca operatia a produs deja un efect**.

Daca serviciul spune ca datele sunt invalide, repetarea aceleiasi cereri nu le corecteaza. Daca autentificarea a expirat, este nevoie de o decizie despre credentale, nu de o bucla rapida. Pentru erori temporare de retea, limitari de rata ori indisponibilitate a serviciului poate fi potrivita o noua incercare, cu timeout si o pauza crescatoare, eventual respectand timpul de asteptare cerut de furnizor.

Problema grea apare cand clientul nu primeste un raspuns, dar serverul a executat deja actiunea. Un exemplu este crearea unei plati: conexiunea cade dupa ce plata s-a inregistrat. O noua cerere fara control poate duplica efectul. Unele API-uri folosesc **chei de idempotenta**, care permit recunoasterea cererii repetate, dar comportamentul lor si perioada de pastrare sunt specifice furnizorului [S53].

Un workflow robust are trei stari distincte: `confirmed`, `failed` si `unknown`. In starea `unknown`, procesul verifica sistemul de evidenta inainte sa reaplice operatia. Pentru evenimente, identificatorii procesati trebuie pastrati intr-un mecanism durabil, nu doar intr-o lista temporara din memoria programului.

**De retinut:** siguranta unei reincercari depinde de semantica operatiei si de mecanismul care previne duplicatele, nu de numarul de retry-uri.

Un client SDK poate avea retry-uri automate. Daca il infasuram intr-un alt mecanism de retry, numarul de cereri poate creste multiplicativ. Exemplu: trei incercari la nivelul SDK, repetate de patru ori la nivelul aplicatiei, inseamna pana la 12 incercari, nu sapte. Definim un buget comun de incercari si timp total, o limita de concurenta, backoff cu jitter si o politica pentru Retry-After atunci cand este furnizat. HTTP 429 semnaleaza limitarea ratei, dar nici el, nici un timeout nu autorizeaza automat repetarea unei operatii cu efect extern. Dupa ce un raspuns streaming a inceput sa fie afisat, o noua generare poate duplica textul deja transmis; folosim o stare de raspuns partial si o politica explicita de reluare. [S84, S85, S89].

Testam doua cereri simultane cu request_id diferit pentru aceeasi operatie de business, timeout dupa commit si expirarea cheii furnizorului. Reutilizam cheia persistenta a aceleiasi operatii si parametrii aprobati; nu generam una noua doar pentru ca raspunsul lipseste. Rezervarea locala trebuie corelata cu starea serviciului extern; o tranzactie locala nu garanteaza atomicitate intre servicii. Cand cheia a expirat si efectul nu poate fi reconciliat, pastram UNKNOWN si escaladam in loc sa repetam. [S53, S84].

