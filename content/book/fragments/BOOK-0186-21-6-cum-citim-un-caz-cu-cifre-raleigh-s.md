### 21.6. Cum citim cazurile cu cifre: Raleigh, Cordoba si METR

<a id="216-cum-citim-un-caz-cu-cifre-raleigh-si-cordoba"></a>

Pana aici am lucrat cu simulari. In realitate, o sa intalnesti comunicate de presa si pagini de proiect care spun lucruri ca "costuri reduse cu 66%". Nu le tratam nici ca minciuni, nici ca dovezi. Le citim cu un set de intrebari. Un comunicat de furnizor si o pagina de proiect ne servesc drept primele exercitii; nu le validam independent. Al treilea exemplu analizeaza un studiu de teren randomizat, cu o metodologie publicata si limite explicite.

**Exemplul 1: Raleigh (Carolina de Nord).** Pe 8 octombrie 2026, ServiceNow a publicat un comunicat despre agentii AI din Raleigh [S34]. La verificarea din 7 decembrie 2026, versiunea Investor Relations mentioneaza reducerea cu 66% in titlu si in text; versiunea Newsroom, cu aceeasi data, nu mai include procentul. Motivul diferentei nu este precizat in paginile consultate. Comunicatul spune ca biroul de asistenta IT al orasului are patru oameni si deserveste 4.400 de angajati ai primariei. Versiunea Investor Relations atribuie cifra de 66% redirectionarii timpului personalului. Este o afirmatie a furnizorului, nu o reducere financiara confirmata independent. Alte cifre din text: o rata de deviere de 98% pentru agentul de autoservire Ral-E, 98% dintre rezumatele de incidente generate de AI acceptate fara modificari si aproape jumatate dintre cererile de suport IT rezolvate autonom, cu o tinta de 85%. Directorul de informatica al orasului, Mark Wittenburg, spune: "We're introducing AI deliberately, building trust step by step and keeping our people in the loop."

Ce lipseste: versiunea care indica procentul nu precizeaza perioada de masurare, nu spune fata de ce s-a calculat scaderea de 66% si nu explica ce intra la "costuri". Nu apar sume in bani. Iar "aproape jumatate" este un rezultat, pe cand 85% este o tinta. Declaratia despre incredere si implicarea oamenilor ilustreaza abordarea graduala din aceasta carte.

**Exemplul 2: Cordoba (Argentina).** Pe 21 septembrie 2026, baza de date OECD.AI a adaugat o initiativa a provinciei Cordoba, "AI for resilient digital government services", despre un sistem de operare asistat de AI pentru infrastructura cloud a administratiei [S30]. Pagina vorbeste despre peste 3,8 milioane de locuitori deserviti si despre un MVP care a tratat "more than 25 incidents with over 90% success", cu timpul de diagnostic redus de la aproximativ o ora la sub trei minute. Rezultatele par raportate de proiect insusi, iar pagina nu spune ca au fost verificate independent.

Observatii de cititor atent: pagina da in prezentare cifra de 66 de conturi AWS, dar in alta sectiune vorbeste despre extinderea la 26 de conturi de productie, fara sa explice relatia dintre ele. Spune ca faza curenta "operates strictly in read-only mode", dar descrie si un flux in sapte etape cu o etapa de executie si un sistem care a tratat incidente "autonomously". Poate exista o explicatie simpla, de exemplu faze diferite. Pagina nu o da. Nu avem date de baza, numarul exact al incidentelor sau definitia unui "incident"; sursa raporteaza doar limita inferioara de peste 25.

**Lista de intrebari pentru orice astfel de cifra:**

1. **Cine o raporteaza?** Furnizorul, clientul sau un tert independent?
2. **Ce perioada acopera?** O luna, un an, un pilot?
3. **Fata de ce se compara?** Care este situatia de dinainte, masurata cum?
4. **Ce inseamna exact metrica?** "Cost" inseamna bani cheltuiti mai putin sau timp reorientat catre alte sarcini? "Succes" inseamna rezolvat sau inchis?
5. **Cat de mare e esantionul?** 25 de incidente sau 25.000?
6. **Rezultat sau tinta?** Cifrele aspirationale se amesteca usor cu cele obtinute.
7. **E coerent textul cu el insusi?** Numere sau faze care se bat cap in cap sunt un semnal sa ceri clarificari.
8. **Exista o a doua sursa?** Fara ea, retii cifra ca "afirmata de", nu ca "dovedita".

Aplicata asupra propriilor tale proiecte, aceeasi lista te protejeaza de entuziasmul de dupa o demonstratie reusita. Cazurile de mai sus sunt, ca exemple de comunicare publica, utile tocmai pentru ce lasa nespus, nu pentru ca ar fi false.

**Exemplul 3: experiment controlat pe proiecte reale (METR).** Spre deosebire de comunicatul furnizorului si de pagina proiectului, acesta este un studiu de teren publicat la 10 iulie 2025 [S117]. Intre februarie si iunie 2025, 16 dezvoltatori experimentati au lucrat pe 246 de sarcini reale (bug-uri, functionalitati, refactorizari) din repository-uri open source pe care le cunosteau. Sarcinile au fost repartizate aleatoriu intre conditia cu AI permis si cea fara AI generativ. Participantii au raportat timpul de implementare si au inregistrat ecranul; uneltele au inclus in principal Cursor si modele Claude 3.5/3.7 Sonnet.

**Rezultat masurat:** estimarea a fost de 19% mai mult timp de implementare cu AI permis (interval de incredere 95% raportat ulterior: +2% pana la +39%). Participantii credeau, inclusiv dupa experiment, ca AI ii accelerase. Autorii au observat activitati suplimentare de prompting, asteptare si verificare, intre alti factori posibili. Studiul nu izoleaza efectul unui singur agent, model sau instrument si nu masoara productivitatea tuturor dezvoltatorilor [S117].

**Ce a mers prost in masurarea ulterioara:** la 24 februarie 2026, METR a explicat ca al doilea experiment avea probleme de selectie (dezvoltatori sau sarcini care evitau conditia fara AI), schimbarea remuneratiei si dificultati de masurare a timpului cand ruleaza mai multi agenti simultan. Datele sugerau o posibila accelerare, dar autorii au apreciat ca nu permit o estimare fiabila a efectului curent [S117]. Rezultatul din 2025 este o observatie istorica, nu o estimare pentru modelele de astazi.

**Lectie pentru arhitectura:** inregistreaza timpul total pana la acceptare, inclusiv asteptare, verificare, corectii si reexecutare; compara sarcini reprezentative si calitatea rezultatelor, nu doar tokeni sau numarul de agenti. Raporteaza separat esecurile si cazurile omise. Acesta este un studiu extern masurat, nu o executie proprie a monografiei si nici o demonstrare a unui sistem complet autonom.

