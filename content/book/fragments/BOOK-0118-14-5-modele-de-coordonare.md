### 14.5. Modele de coordonare

**Secvential:** Research da specificatia, Development implementeaza, QA verifica. Simplu de urmarit, dar uneori lent.

**Paralel:** mai multi agenti lucreaza pe sarcini independente, iar rezultatele se agrega. Bun cand munca se poate imparti fara conflicte.

**Orchestrator si lucratori:** un coordonator descompune dinamic o cerere si imparte sarcini unor executanti. Potrivit cand subdiviziunile depind de problema concreta.

**Evaluator si optimizator:** o executie produce rezultatul, alta il evalueaza si da feedback, iar procesul se repeta doar cat timp exista progres verificabil.

**Handoff:** responsabilitatea pentru o sarcina trece la un specialist, cu un contract clar si un context limitat. Nu e o fraza de genul "acum se ocupa colegul"; include identitatea sarcinii, datele transmise si rezultatul asteptat.

Tiparele acestea sunt prezentate si in ghidul Anthropic despre agenti eficienti, a carui recomandare de baza am citat-o deja: complexitate doar cand aduce beneficii masurabile [S10].

Cand agentii vin de la furnizori diferiti, apare nevoia unui limbaj comun intre ei. Protocolul **A2A** (*Agent2Agent*), dezvoltat initial de Google si gazduit acum de Linux Foundation, urmareste sa standardizeze comunicarea intre agenti, iar versiunea 1.0 este prima sa specificatie stabila [S37]. Ca la orice standard, avantajul real apare cand cel putin doua sisteme diferite il implementeaza si il testezi in mediul tau.

**Cum arata o interactiune A2A.** Un Agent Card descrie identitatea, interfetele, capabilitatile si cerintele de securitate ale agentului. Clientul transmite un mesaj autorizat. Serverul poate raspunde direct printr-un Message sau poate crea un Task cu identificator, stare si eventuale artefacte (rezultate). Clientul poate consulta starea sau primi actualizari, in functie de capabilitatile negociate. Specificatia defineste inclusiv operatii de anulare; verifica versiunea si suportul implementarii [S113].

Exemplu didactic: agentul A cere agentului B sa verifice o factura si transmite doar datele autorizate. B returneaza rezultatul si dovezile. Daca raspunsul se pierde, A consulta starea folosind identificatorul disponibil, nu presupune ca sarcina nu a rulat. Un Agent Card declara capabilitati, nu certifica increderea, iar un Task finalizat nu dovedeste corectitudinea facturii. Orchestratorul ramane responsabil pentru autorizare, bugete, reconciliere si acceptare. Pentru agenti din acelasi proces, apelurile locale sau o coada pot fi mai simple. Vezi si sectiunea 7.4.

