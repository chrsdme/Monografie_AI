# 20. Cost, viteza, calitate si alegerea unei complexitati justificate

## 20.1. Costul real depaseste factura de tokeni

Intr-un sistem cu agenti consumi resurse pentru inferenta, cautare, stocare, unelte, rularea testelor si monitorizare. Unele servicii factureaza separat intrarile, iesirile, stocarea sau apelurile de unelte. Un model local nu elimina costurile: hardware-ul, energia, mentenanta si timpul operatorului raman relevante. Nu exista un pret universal si nu construim decizii pe tarife care se pot schimba oricand.

Un detaliu mai putin cunoscut: acelasi text poate cere un numar diferit de tokeni in limbi diferite. Un studiu din 2023 a constatat ca acelasi continut poate necesita pana la circa 15 ori mai multi tokeni in unele limbi fata de altele, ceea ce afecteaza si costul, si cat context incape [S38](../anexe/bibliografie.md#s38). Nu avem aici o cifra verificata pentru romana, deci masoara pe textele tale reale cu tokenizatorul modelului pe care il folosesti.

## 20.2. De ce mai multi agenti pot incetini sistemul

Sa zicem ca o sarcina simpla se rezolva cu un apel de model si un test. Daca o imparti intre patru agenti, adaugi pregatirea contextului, transferuri, verificarea contractelor si sintetizarea rezultatelor. Poate iesi mai lent si mai scump. Paralelizarea ajuta doar cand munca se poate separa, exista resurse suficiente si costul coordonarii nu anuleaza castigul.

Un sistem cu sase instante care folosesc acelasi model pe un singur accelerator nu e automat de sase ori mai rapid. Serviciul poate pune cererile la coada, poate imparti capacitatea sau poate atinge limitele de memorie. De aceea masori **durata completa a workflow-ului**, nu doar viteza unui apel individual.

## 20.3. Metrici care merita urmarite

**Rata de succes verificata**, nu doar rata de raspuns. **Timpul pana la rezultatul acceptat**, nu doar timpul primei iesiri. **Costul pe sarcina acceptata**, nu doar costul unui apel. **Frecventa interventiilor umane**, **numarul de retry-uri**, **erorile critice** si **timpul de recuperare** sunt indicatori utili. Un model mai ieftin care produce multe reparatii poate ajunge mai scump pe rezultatul final.

Costul pe sarcina acceptata = costul total al tuturor rularilor din perioada masurata (inclusiv esecuri, reincercari, corectii, verificare si costuri de infrastructura alocate explicit) impartit la numarul sarcinilor distincte acceptate si verificate. Daca acest numar este zero, indicatorul este nedefinit, nu zero. Raportam separat numarul total de sarcini, rata de acceptare si defectele.

## 20.4. O matrice simpla de decizie

| Situatie | Solutie de la care merita sa pornim |
|---|---|
| Intrebare sau explicatie | Chatbot, fara autonomie |
| Analiza unui document | Model + document + verificare |
| Date actuale dintr-o sursa | Tool / API cu raspuns validat |
| Proces repetitiv si fix | Script sau workflow determinist |
| Exceptii nestructurate | Agent cu unelte limitate |
| Mai multe responsabilitati reale | Agenti specializati + orchestrare |
| Operatii cu miza mare | Controale independente, aprobare si audit |

Matricea nu e lege. E un antidot impotriva supraingineriei. Alegi cea mai simpla solutie care satisface cerintele, apoi cresti complexitatea pe baza dovezilor.

## 20.5. Doua parghii concrete de cost

Cand promptul tau are o parte lunga si stabila (instructiuni, documentatie, exemple), poti folosi *prompt caching*, un mecanism prin care furnizorul reutilizeaza partea deja procesata. Documentatia Anthropic spune ca asta "significantly reduces processing time and costs for repetitive tasks or prompts with consistent elements" si indica, pentru cache-ul de 5 minute, o scriere la 1,25 ori pretul de baza al tokenilor de intrare si o citire la 0,1 ori acel pret [S39](../anexe/bibliografie.md#s39). Sunt cifre ale unui furnizor, valabile la data consultarii, cu exceptii pe model. Verifica tarifele curente si masoara pe traficul tau.

A doua parghie este rutarea: sarcinile simple merg pe un model mai ieftin, cele grele pe unul mai capabil, cu masurarea erorilor de rutare (sectiunea 14.3). Ambele functioneaza doar daca ai o evaluare care iti spune ca se pastreaza calitatea.

Un cache de raspunsuri finale este diferit de prompt caching si KV cache. Daca reutilizam raspunsuri, cheia de cache trebuie sa delimiteze identitatea si permisiunile solicitantului, datele si versiunea lor, configuratia modelului si tipul de sarcina. O potrivire textuala a intrebarii nu este suficienta: "care este soldul?" poate avea raspunsuri diferite pentru doi clienti. Pentru informatii schimbatoare folosim expirare sau invalidare; nu refolosim automat rezultate ale actiunilor cu efect extern. Orice optimizare de cost se verifica prin aceleasi teste de calitate si securitate. [S91](../anexe/bibliografie.md#s91).

## 20.6. Cum calculam valoarea unui pilot, nu doar costul API-ului

O automatizare poate avea un pret mic pe apel si un cost mare pe rezultat acceptat, daca necesita multe corectii. Pentru un pilot, stabilim mai intai **baseline-ul**: timpul efectiv consumat azi, numarul de cazuri, erorile si costurile asociate interventiilor umane. Apoi masuram aceleasi lucruri dupa introducerea workflow-ului.

Un exemplu exclusiv ilustrativ: daca un proces economiseste 12 ore pe saptamana, costul intern al unei ore este 20 de unitati monetare, iar procesul ruleaza 48 de saptamani, valoarea aritmetica a timpului eliberat este `12 x 20 x 48 = 11.520` de unitati monetare pe an. Aceasta **nu este economisire financiara demonstrata**: timpul eliberat poate fi redistribuit, iar mentenanta si verificarea pot adauga costuri.

In raportul pilotului trebuie separate: costurile de infrastructura, costul modelului si al uneltelor, timpul de corectare, timpul de supraveghere si consecintele erorilor. Indicatorul util este adesea **costul pe sarcina acceptata si verificata**, nu doar numarul de tokeni consumati. Un beneficiu economic se afirma numai dupa compararea cu situatia initiala si dupa explicarea ipotezelor.

Exemplu didactic: 100 de sarcini costa in total 200 de unitati, incluzand esecurile si corectiile, iar 80 sunt acceptate. Costul per sarcina acceptata este 2,50 unitati; rata de acceptare este 80%. Daca niciuna nu este acceptata, costul per sarcina acceptata este nedefinit, dar costul total si esecurile se raporteaza. Vezi 20.3.

## 20.7. Masurarea unui serviciu de inferenta

Pentru un serviciu partajat, masuram separat prefill (procesarea intrarii), decode (generarea tokenilor noi), TTFT, ritmul tokenilor si durata completa. Un singur numar de tokeni pe secunda poate ascunde cozi lungi ori performanta slaba la concurenta. Raportam medianele si percentilele de latenta, lungimea intrarii si iesirii, modelul, precizia, hardware-ul si numarul de cereri concurente. Comparam configuratii cu acelasi set de sarcini si verificam calitatea, nu doar viteza. [S70](../anexe/bibliografie.md#s70).

Batching permite procesarea mai multor cereri impreuna, dar poate schimba latenta individuala. Un gateway de modele poate gestiona autentificarea, rutarea, limitele si contorizarea; nu este acelasi lucru cu serverul care efectueaza calculele. Rutarea spre un model mai ieftin trebuie conditionata de rezultatele evaluarii si de limitele de securitate si confidentialitate, nu doar de pretul per token.


## 20.8. Costul per rezultat acceptat

Aduna costurile tuturor rularilor, inclusiv cele intrerupte, verificarile, mediul de executie si efortul uman raportat. Imparte costul monetar total la numarul rezultatelor acceptate. Raporteaza minutele de review separat daca nu le-ai convertit intr-un cost. Cand nu ai niciun rezultat acceptat, raporteaza totalul si rata de acceptare. Nu ai un cost per rezultat pentru acel lot.

Agency studiaza optimizari in harness fara a schimba modelul. JevAgentHarness studiaza delegarea unor decizii catre un model mai mic, cu praguri calibrate in flux. AgentCgroup masoara consumul OS si variatia dintre apeluri. Pentru laborator, tine modelul fix initial, masoara viteza si costul pe etape si pastreaza o singura schimbare de configurare intre conditii [S137](../anexe/bibliografie.md#s137), [S140](../anexe/bibliografie.md#s140), [S157](../anexe/bibliografie.md#s157).
