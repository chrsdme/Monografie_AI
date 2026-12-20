# 7. Cum ajunge AI-ul sa foloseasca instrumente

## 7.1. De la raspuns text la un apel concret

Intreaba un model "Cat e afara acum la Brasov?". Poate sti cum e clima orasului, dar nu stie temperatura reala din minutul acela. Pentru informatii actuale are nevoie de o sursa externa. O **unealta** (*tool*) poate fi o functie meteo, un calculator, o cautare, un program care citeste un fisier sau o operatie intr-un sistem de gestiune.

La **tool calling**, modelul propune un apel structurat, de exemplu `get_weather(city="Brasov", country="RO")`. O componenta a aplicatiei il interpreteaza, verifica permisiunile si argumentele, ruleaza unealta si trimite rezultatul inapoi. Abia apoi modelul formuleaza raspunsul final. In schemele obisnuite, modelul nu executa codul doar pentru ca a scris un text care seamana cu o comanda. Executia apartine runtime-ului care are acces la unealta [S06](../anexe/bibliografie.md#s06).

## 7.2. Urmarirea completa a unei operatii meteo

Sa zicem ca utilizatorul intreaba: "Cat e de cald la Paris, Franta?". Sistemul poate produce un jurnal simplificat:

```text
run_id: meteo-104
cerere: "Paris, Franta, acum"
tool_call: geocode(city="Paris", country="FR")
tool_result: latitude=48.86, longitude=2.35
tool_call: weather(latitude=48.86, longitude=2.35)
tool_result: temperature=18.2, observed_at=...
raspuns_final: "La Paris sunt 18,2 grade..."
validare: orasul corespunde; valoarea se potriveste; sursa este recenta
```

Valorile sunt ilustrative, nu o observatie meteo reala. Ideea e ca fiecare veriga se poate inspecta. Daca raspunsul iese gresit, poti vedea daca s-a ales Paris din Texas, daca serviciul a returnat date vechi sau daca modelul a copiat prost temperatura.

## 7.3. API si conector nu sunt acelasi lucru

API-ul defineste cum ceri functii de la un serviciu. Un **conector** este o integrare care adapteaza serviciul pentru o anumita aplicatie: autentificare, lista de operatii, conversia datelor, tratarea erorilor. Un conector pentru email poate oferi operatiile "cauta mesaje", "citeste mesaj" si "pregateste raspuns". Utilizatorul nu trebuie sa cunoasca endpointurile HTTP pe care conectorul le foloseste in fundal.

Un conector nu inseamna automat acces complet. Permisiunile pot fi doar de citire sau pot include scriere, stergere si trimitere. Aceste diferente fac parte din arhitectura, nu sunt un detaliu de decor.

## 7.4. Ce este MCP si de ce a aparut

**Model Context Protocol** (MCP) este un protocol pentru conectarea aplicatiilor AI la unelte si surse de context prin interfete standardizate. In loc sa construiesti o integrare diferita pentru fiecare pereche aplicatie-serviciu, folosesti componente interoperabile. Documentatia descrie rolurile de host, client si server, precum si conceptele *tools*, *resources* si *prompts* [S07](../anexe/bibliografie.md#s07).

Documentatia insasi spune cu precizie ce acopera protocolul: "MCP focuses solely on the protocol for context exchange", adica nu dicteaza cum folosesc aplicatiile modelele sau cum isi gestioneaza contextul [S07](../anexe/bibliografie.md#s07). Un server MCP pentru un sistem de fisiere ar putea expune citirea unui document. Un server pentru o baza de date ar putea oferi cautari autorizate si informatii despre schema. MCP nu garanteaza insa siguranta, calitatea datelor sau dreptul de acces. Acestea depind de configuratia hostului, de autentificare, de autorizare si de felul in care sunt scrise uneltele.

Pe 9 decembrie 2025, Anthropic a donat MCP catre Agentic AI Foundation, un fond gazduit de Linux Foundation, alaturi de alte doua proiecte (goose si AGENTS.md), ca sa ramana deschis si neutru fata de furnizori [S40](../anexe/bibliografie.md#s40). Asta nu face protocolul perfect, dar schimba cine decide evolutia lui.

Specificatia evolueaza. Versiunea de protocol 2026-07-28 marcheaza, de exemplu, mecanismele *sampling* si *logging* ca depreciate [S07](../anexe/bibliografie.md#s07). Pentru un sistem real, verifica versiunea pe care o implementezi.

MCP nu este nici obligatoriu. O functie Python apelata direct poate fi cea mai simpla unealta pentru un proiect mic. Protocolul isi arata valoarea cand ai nevoie de interoperabilitate intre aplicatii si servicii.

**MCP versus A2A.** MCP conecteaza aplicatia AI la unelte si surse de context. A2A (Agent2Agent) standardizeaza interactiunea dintre agenti implementati independent: descoperire, mesaje, stari ale sarcinilor si artefacte. Protocoalele sunt complementare. Un agent de facturare poate folosi MCP pentru a citi o factura si A2A pentru a cere unui agent contabil sa o verifice. Niciunul nu inlocuieste autorizarea sau verificarea rezultatului. Vezi [sectiunea 14.5](https://chrsdme.github.io/Monografie_AI/partea-3/14-orchestrare/#145-modele-de-coordonare) [S113](../anexe/bibliografie.md#s113).

## 7.5. Unelte care doar citesc si unelte care schimba lumea

Cautarea documentelor nu e acelasi lucru cu stergerea lor. Citirea unei facturi e altceva decat emiterea unei plati. Intr-un sistem controlat, fiecare unealta are un nume clar, o schema pentru argumente, permisiuni minime si rezultate usor de inspectat. Pentru actiunile cu efecte ireversibile sau financiare ai nevoie de aprobari si verificari in plus.

Exemplu: `draft_email(recipient, body)` poate salva o ciorna fara sa o trimita. `send_email(recipient, body)` produce un efect in lumea reala. Chiar daca ambele apeleaza acelasi model pentru text, riscul operational nu e acelasi.

Un contract de unealta trebuie sa fie inteligibil si pentru model, si pentru programul care il verifica. Numele indica operatia concreta; descrierea explica in ce situatii se foloseste si cand nu; parametrii au tipuri, valori permise si limite. De exemplu, o unealta read_invoice(invoice_id) returneaza datele strict necesare si un identificator de sursa, nu intreaga baza de date. Un raspuns de eroare controlat poate contine un cod precum NOT_FOUND sau INVALID_ARGUMENT si indicatii sigure de remediere. Nu expunem exceptii brute, secrete ori cai interne. Restrictiile declarate in schema nu inlocuiesc validarea si autorizarea pe server. Masuram separat selectarea uneltei, validitatea argumentelor si rezultatul operatiunii. [S10](../anexe/bibliografie.md#s10), [S77](../anexe/bibliografie.md#s77).

## 7.6. Tool choice: cine hotaraste daca se foloseste unealta?

In modul `auto`, modelul poate decide singur daca cere unealta, in functie de API si de instructiuni. Daca unealta e obligatorie pentru sarcina, aplicatia trebuie sa o impuna sau sa verifice in cod ca apelul necesar a avut loc. Un prompt ca "nu inventa vremea" ajuta, dar nu ajunge ca garantie daca runtime-ul accepta raspunsuri fara apelul la sursa.

**De retinut:** calitatea unui agent cu unelte depinde cel putin de trei lucruri: decizia de a folosi unealta, argumentele trimise si interpretarea rezultatului. Fiecare se evalueaza separat.

## 7.7. Ce schimba o versiune de protocol si ce nu schimba

Un protocol este un contract intre componente, nu o garantie ca rezultatul final va fi bun. Specificatia MCP din 28 iulie 2026 descrie un nucleu de cereri fara stare implicita (*stateless*), negocierea capabilitatilor si extensii optionale, pe langa uneltele, resursele si prompturile deja prezentate [S57](../anexe/bibliografie.md#s57). In acest context, "fara stare" se refera la schimbul de cereri al protocolului, nu inseamna ca aplicatia ta nu poate avea sesiuni sau memorie persistenta.

Sa luam un server MCP care expune o functie de citire a unei facturi. Protocolul poate ajuta clientul sa descopere unealta si sa transmita argumentele intr-o forma comuna. Dar **nu decide singur** daca utilizatorul are dreptul la factura, daca documentul este versiunea corecta sau daca informatiile obtinute pot fi trimise altui serviciu. Aceste verificari raman la implementare, autentificare, autorizare si politica aplicatiei. Nici descrierea unei unelte externe nu trebuie tratata ca instructiune de incredere implicita [S57](../anexe/bibliografie.md#s57).

Aceeasi disciplina se aplica raspunsurilor din API-ul modelului. Intr-un flux cu unelte, trebuie deosebit un raspuns final de o oprire cauzata de limita de tokeni, de o suspendare ori de un refuz. Un motiv de oprire care nu cere unealta **nu echivaleaza automat cu succesul** [S59](../anexe/bibliografie.md#s59). In jurnalul unui agent, starea `completed` se acorda dupa verificarea rezultatului, nu dupa simpla iesire din bucla.

**De retinut:** interoperabilitatea reduce munca de integrare. Permisiunile, validarea, limitele si dovada finalizarii raman responsabilitatea sistemului construit peste protocol.

## 7.8. Skill, plugin, hook si MCP in acelasi exemplu

Un skill descrie un procedeu reutilizabil, de exemplu cum verifici receptia unei modificari de documentatie. Un plugin distribuie componente pentru un client. Un hook se declanseaza la un eveniment configurat, iar un server MCP ofera clientului capabilitati prin protocol. Poti pastra verificarea din laborator ca script apelat manual. Un skill ii explica agentului cand sa o ceara, iar un hook poate cere rularea ei dupa un eveniment potrivit. Adauga MCP cand ai o resursa externa concreta de consultat [S125](../anexe/bibliografie.md#s125), [S126](../anexe/bibliografie.md#s126).

Incepe cu un skill care nu modifica fisiere. Verifica doua cereri potrivite, de pilda "verifica linkul catre runbook" si "confirma testul din README", si doua cereri apropiate care trebuie sa ramana in afara lui. Skill++ studiaza interferenta dintre descrierile skillurilor, inclusiv cazurile in care unul nou preia cereri destinate altuia. Dupa instalarea unui plugin, verifica inventarul componentelor active si repeta probele. Inlatura pachetul daca nu mai serveste sarcinii [S138](../anexe/bibliografie.md#s138).
