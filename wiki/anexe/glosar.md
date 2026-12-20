# Anexa A. Dictionar de termeni: de la vocabularul de baza la arhitecturi agentice

Glosarul este in ordine alfabetica, nu in ordinea aparitiei. Explicatiile complete se gasesc in capitolele corespunzatoare. Definitii generale pot fi consultate si in glosarul Stanford HAI [S18](../anexe/bibliografie.md#s18). Cand un termen are sensuri diferite in produse diferite, am ales intelesul operational folosit in aceasta carte.

**A2A (Agent2Agent).** Protocol deschis pentru comunicarea dintre agenti de la furnizori diferiti, dezvoltat initial de Google si gazduit acum de Linux Foundation.

**Ablatie (ablation study).** Experiment in care modificam sau eliminam controlat o componenta a sistemului pentru a observa influenta ei, pastrand pe cat posibil celelalte conditii comparabile.

**Agent AI.** Componenta software care urmareste un obiectiv si poate decide, in limite definite, ce actiune sa execute si cum sa foloseasca rezultatul. Nu orice chatbot este automat un agent.

**Agent de coding (AI coding agent).** Agent specializat in activitati de dezvoltare software, cu acces controlat la cod, unelte si teste.

**AGPL-3.0.** Licenta copyleft cu o prevedere suplimentara pentru oferirea sursei corespunzatoare utilizatorilor care interactioneaza prin retea cu o versiune modificata, in conditiile sectiunii 13.

**AI Employee (angajat digital).** Eticheta operationala/comerciala pentru un sistem care gestioneaza responsabilitati recurente, cu automatizari si eventual agenti. Nu este un standard tehnic sau un nou tip de model.

**ANN (Approximate Nearest Neighbour).** Cautare aproximativa a vecinilor cei mai apropiati, cu un compromis masurabil intre viteza si fidelitatea recuperarii.

**Apel de unealta (tool call).** Cererea structurata prin care modelul solicita o operatie externa. Unealta este executata de mediul de lucru, nu de simpla generare a textului.

**API (Application Programming Interface).** Interfata prin care doua programe comunica. De exemplu, o aplicatie cere unui serviciu meteo temperatura pentru o localitate si primeste date structurate.

**API gateway.** Intermediar pentru cereri API; poate aplica autentificare, rutare, limite si monitorizare.

**Artefact.** Rezultat identificabil si versionabil al unui proces, precum un raport, un scenariu ori un fisier video. Aprobarile trebuie legate de o versiune concreta.

**ASR / STT (speech-to-text).** Recunoasterea automata a vorbirii si transcrierea ei in text.

**Attention (mecanism de atentie).** Calculul unei combinatii ponderate de reprezentari, in functie de relatiile dintre query si key.

**Audit adversarial (antagonistic review).** Revizuire care cauta activ greseli, ambiguitati, dependente ascunse si cazuri limita, in loc sa urmareasca aprobarea automata a planului.

**Autentificare.** Verificarea identitatii utilizatorului sau serviciului care solicita o operatie.

**Automatizare deterministica.** Proces in care pasii si regulile sunt stabilite explicit. Aceleasi date, in aceleasi conditii, ar trebui sa duca la acelasi rezultat.

**Autorizare.** Verificarea dreptului unei identitati de a consulta date ori executa o operatie. Un prompt nu poate inlocui verificarea tehnica.

**Backoff.** Pauza care creste intre doua reincercari ale unei operatii esuate, ca sa nu supraincarci un serviciu deja in dificultate.

**Backpropagation.** Calculul gradientilor unei functii de pierdere prin regula lantului, prin straturile unei retele.

**Baseline.** Masurarea situatiei initiale, folosita pentru comparatie dupa o modificare. Poate include timpul, costul, erorile si interventiile umane.

**Batch.** Grup de exemple procesate la un pas.

**Baza de date vectoriala.** Sistem de stocare si cautare a vectorilor, de regula cu metadate si operatii de similaritate.

**Benchmark.** Test standardizat pentru compararea unor modele sau sisteme. Un benchmark bun precizeaza setul de sarcini, metoda de evaluare si limitarile.

**Bi-encoder.** Arhitectura care transforma separat interogarea si documentul in vectori comparabili.

**BM25.** Metoda de clasare a documentelor pe baza potrivirii termenilor cautati, folosita frecvent in recuperarea lexicala. Este utila la nume, coduri si expresii exacte, dar nu intelege singura toate sinonimele.

**Bootstrap (cartografiere initiala).** Etapa de inventariere a structurii si regulilor unui proiect existent, pentru ca un agent sa poata lucra pe baza unor informatii explicite.

**BPE (Byte Pair Encoding).** Metoda de construire a unitatilor de tokenizare prin imbinarea iterativa a perechilor frecvente; exista variante bazate pe octeti.

**Bucla agentica.** Secventa repetata *observa, decide, actioneaza, verifica*. O bucla corecta are conditii de oprire si limita de resurse.

**Cache de raspuns (response cache).** Stocarea unui rezultat reutilizabil in conditii explicite de identitate, versiune si valabilitate.

**Calibrarea evaluatorului.** Compararea notelor unui evaluator automat cu exemple revizuite de oameni, pentru a identifica erori, indulgenta, severitate sau instabilitate a judecatii.

**Cautare hibrida (hybrid search).** Combinarea cautarii lexicale si a cautarii semantice pentru recuperarea documentelor. Metoda de combinare trebuie testata pe colectia concreta.

**Cautare semantica.** Recuperare orientata spre sensul interogarii, nu exclusiv spre potrivirea exacta a cuvintelor.

**Cautare vectoriala.** Recuperarea continutului prin compararea reprezentarilor numerice (embeddinguri). Ajuta la gasirea textelor similare semantic, nu garanteaza corectitudinea lor.

**Checkpoint.** Punct de salvare a starii, din care executia poate fi reluata dupa o intrerupere, fara a repeta tot procesul.

**Cheie de idempotenta.** Identificator unic al unei cereri cu efecte externe, folosit pentru a recunoaste reincercarile si a evita duplicatele, de exemplu la rambursari.

**Chunking.** Impartirea materialului in fragmente indexabile, cu pastrarea structurii si provenientei cand este posibil.

**Citire dupa executie (read-back).** Verificarea starii la sursa care detine rezultatul, dupa o operatie cu efect.

**Clasa de agenti.** Categorie logica de responsabilitati, precum Research, Development sau QA. Este un termen de proiectare folosit aici, nu neaparat o clasa din limbajul Python.

**Codebase (baza de cod).** Ansamblul codului sursa, configuratiilor si componentelor unui proiect software.

**Comprehension Check.** Verificare in care un evaluator fara istoricul discutiilor explica o specificatie pentru a descoperi parti ambigue sau neintelese.

**Computer use.** Interactiune a unui agent cu interfete software prin observatii vizuale sau structurale si actiuni de intrare autorizate.

**Concept brief.** Document scurt care fixeaza scopul, cerintele, constrangerile, intrebarile deschise si directia propusa inaintea specificatiei detaliate.

**Conector.** Integrare care face un serviciu extern accesibil unei aplicatii. Poate gestiona autentificarea, operatiile, conversia datelor si erorile.

**Contaminarea evaluarii (data contamination).** Situatie in care datele sau raspunsurile unui test presupus independent influenteaza dezvoltarea sau evaluarea, astfel incat scorul nu mai reprezinta o verificare separata.

**Context.** Informatiile furnizate modelului intr-o cerere sau sesiune, inclusiv instructiuni, mesaje, documente si rezultate ale uneltelor.

**Context engineering.** Selectarea, ordonarea si actualizarea informatiei accesibile modelului pentru o anumita sarcina.

**Contract de iesire.** Definirea explicita a rezultatului asteptat: campuri, format, conditii de validare si tratamentul erorilor.

**Copyleft.** Familie de licente care impun obligatii de reciprocitate pentru anumite utilizari sau distribuiri ale operelor acoperite.

**Cross-encoder.** Model care evalueaza impreuna o interogare si un candidat, de exemplu pentru reranking.

**Cross-entropy.** Functie de pierdere care penalizeaza probabilitatea scazuta atribuita tintei.

**Cuantizare (quantization).** Reprezentarea ponderilor sau a altor valori numerice cu precizie redusa, pentru eficienta, cu efecte asupra calitatii care trebuie evaluate.

**CUDA.** Platforma NVIDIA pentru calcul paralel accelerat, inclusiv antrenare si inferenta pe GPU compatibile.

**DAG (directed acyclic graph).** Graf orientat fara cicluri, folosit pentru a reprezenta dependentele dintre sarcini: B porneste doar dupa A, C si D pot rula in paralel.

**Design draft.** Prima versiune structurata a proiectarii tehnice, supusa completarii, revizuirii si aprobarii inainte de implementare.

**Distilarea cunostintelor (knowledge distillation).** Antrenarea unui model elev folosind semnale produse de un model profesor sau ansamblu.

**Dovada din starea tinta (target-state evidence).** Observatie din aplicatia, serviciul sau fisierul care trebuia sa se schimbe.

**DPO (Direct Preference Optimization).** Adaptare pe perechi preferat/respins, fara model de recompensa antrenat separat in formularea standard.

**Drift Report.** Raport care compara documentatia aprobata cu implementarea actuala pentru a identifica abateri posibile. Diferentele necesita analiza, nu sunt automat defecte.

**Dropout.** Regularizare prin mascarea aleatorie a unor activari in timpul antrenarii.

**Early stopping.** Oprire a antrenarii pe baza unui criteriu prestabilit, frecvent pe validare.

**Efect extern (side effect).** Schimbare produsa intr-un sistem din afara raspunsului textual, de exemplu trimiterea unui email, modificarea unei facturi sau publicarea unui fisier. Poate fi greu ori imposibil de inversat.

**Elephant (rol EGM).** Agentul de proiectare cu context amplu despre proiect; clarifica intentia, alternativele si specificatia, fara sa implementeze cod in faza de design.

**Elephant-Goldfish Model (EGM).** Metoda deschisa de proiectare software asistata de AI in care un agent cu context redacteaza specificatii, iar evaluatori izolati conversational le critica inaintea implementarii. [S45](../anexe/bibliografie.md#s45), [S46](../anexe/bibliografie.md#s46), [S47](../anexe/bibliografie.md#s47).

**Embedding.** Reprezentare numerica a unui continut, utila pentru cautarea fragmentelor apropiate semantic. Asemanarea numerica nu garanteaza adevarul informatiei.

**Epoch.** O parcurgere a setului de antrenare.

**Escalare.** Trimiterea unei situatii catre alt agent, un serviciu specializat sau un operator uman, atunci cand lipsesc datele ori sunt depasite limitele autorizate.

**Evaluare (eval).** Procedura prin care comportamentul modelului sau al sistemului este comparat cu criterii stabilite dinainte. Poate combina reguli, teste si judecata umana.

**Evaluare cu set rezervat (held-out evaluation).** Testare pe exemple care nu au fost folosite pentru ajustarea curenta a promptului, modelului sau sistemului, pentru a reduce supraestimarea performantelor.

**Evaluare de regresie.** Evaluare repetata dupa o modificare, ca sa verifice ca sistemul nu a pierdut ce stia deja sa faca.

**Fallback.** Alternativa controlata folosita cand fluxul principal nu poate continua. De exemplu, o cerere merge la un operator in loc sa fie executata automat.

**Fereastra de context.** Limita de informatie, exprimata in tokeni, pe care modelul o poate procesa intr-o interactiune. Limita declarata nu garanteaza folosirea corecta a tuturor informatiilor.

**Few-shot prompting.** Metoda prin care promptul include cateva exemple de intrare si iesire. Exemplele nepotrivite pot induce o regula gresita.

**Fine-tuning.** Adaptarea unui model prin antrenare suplimentara. Este diferit de adaugarea unui document in context sau intr-o baza RAG.

**Fixture.** Date de test pregatite in avans, cu rezultate cunoscute, care permit verificari repetabile fara servicii reale.

**FlashAttention.** Algoritm pentru calculul attention cu trafic redus intre niveluri de memorie GPU.

**Foundation model.** Model general, antrenat pe date ample, utilizabil pentru mai multe sarcini si eventual adaptat ulterior.

**Gateway LLM.** Intermediar specializat pentru cereri catre modele; distinct de motorul care executa inferenta.

**GGUF.** Format pentru ponderi si metadate de modele, utilizabil cu anumite motoare de inferenta.

**Goldfish (rol EGM).** Evaluator AI lansat intr-o sesiune izolata de istoricul proiectarii. Primeste specificatia si dovezile autorizate, nu explicatiile nescrise din conversatia cu Elephant.

**Goldfish Protocol.** Secventa de verificare EGM care testeaza intelegerea specificatiei, cauta activ defecte si evalueaza pregatirea pentru implementare.

**Gradient descent.** Actualizarea parametrilor in directia opusa gradientului functiei de pierdere, cu o rata de invatare.

**Graf de cunostinte (knowledge graph).** Structura de date cu entitati si relatii explicite intre ele; relatiile pot avea surse, proprietati si intervale de valabilitate. [S48](../anexe/bibliografie.md#s48), [S49](../anexe/bibliografie.md#s49).

**GraphRAG.** Familie de metode RAG care folosesc grafuri; abordarea Edge et al. discutata aici extrage entitati si relatii si foloseste rezumate de comunitati pentru intrebari globale.

**Guardrail.** Control care limiteaza, verifica sau blocheaza comportamentul. Poate fi o regula in cod, o permisiune, o validare sau o aprobare umana.

**Halucinatie.** Continut generat care nu este sustinut de fapte sau de datele disponibile. Nu orice greseala a unui model este o halucinatie.

**Handoff.** Transferul responsabilitatii pentru o sarcina de la un agent la altul, cu un contract clar privind datele transmise si rezultatul asteptat.

**Harness.** Mediul care conecteaza modelul cu uneltele, contextul, starea, regulile si bucla de executie. Poate folosi un model local sau un API cloud.

**Harness engineering.** Proiectarea acelui mediu astfel incat executia sa fie clara, repetabila, observabila si controlabila.

**Hash.** Amprenta calculata din continutul unui fisier, utila pentru compararea versiunilor. Nu dovedeste singura autenticitatea.

**Health Metric (indicator de protectie).** Masura care verifica daca atingerea unui obiectiv degradeaza alte rezultate importante, de exemplu rata redeschiderii tichetelor.

**Hit rate@k.** Proportia intrebarilor pentru care cel putin un rezultat relevant apare in primele k pozitii.

**Hook.** Actiune declansata de un eveniment configurat in runtime; efectul depinde de comanda si permisiunile sale.

**Human-in-the-loop.** Etapa in care o persoana verifica, decide sau aproba anumite actiuni. Nu inseamna ca omul supravegheaza fiecare token.

**Idempotenta.** Proprietate prin care efectul intentionat al repetarii aceleiasi operatii este acelasi ca dupa o singura executie. Logurile si raspunsurile pot diferi; nu garanteaza executie exact o data.

**IDP (Intelligent Document Processing).** Combinatie de extragere, clasificare si verificare a datelor din documente. Poate folosi OCR, reguli, modele de limbaj si operatori umani.

**Implementation Readiness Check.** Verificare daca specificatia contine suficiente detalii pentru implementare si testare, inclusiv interfete, structuri de date, comportamente la eroare si criterii de acceptare.

**Incarcare progresiva (progressive disclosure).** Furnizarea initiala a instructiunilor comune si incarcarea detaliilor relevante la nevoie.

**Inferenta.** Folosirea unui model deja antrenat pentru a genera un raspuns sau o predictie. Nu trebuie confundata cu antrenarea.

**Instanta de agent.** O activare concreta a configuratiei unui agent pentru o sarcina. Mai multe instante pot folosi acelasi model partajat.

**Integritatea evaluarii.** Proprietatea prin care criteriile, mediul, executia si dovezile evaluarii raman protejate impotriva modificarilor neautorizate, iar rezultatul poate fi asociat artefactului si criteriilor efectiv verificate.

**Intent Drift (abatere fata de intentie).** Diferenta dintre obiectivul aprobat si directia efectiva a executiei sau a modificarilor ulterioare.

**Intent Engineering (ingineria intentiei).** Abordare emergenta ce leaga problema, obiectivele, dovezile, constrangerile si verificarea rezultatului unui sistem AI. Nu este un standard unic.

**Intent Specification (Intent Spec).** Document structurat si versionabil care descrie obiectivul, criteriile de succes, limitele, aprobarile si dovezile necesare. Nu impune singur reguli tehnice.

**Intentie operationala.** Scopul unui proces si limitele in care trebuie realizat; diferit de identificarea intentiei dintr-un mesaj individual.

**Izolare de context.** Separarea controlata a istoricului si instructiunilor dintre sesiuni ori agenti, pentru a reduce influenta informatiilor care nu trebuie folosite intr-o evaluare.

**JSON (JavaScript Object Notation).** Format text structurat pentru date, folosit de API-uri si jurnale. Structura si sintaxa pot fi validate automat.

**KV cache.** Stocarea tensorilor key si value ai tokenilor anteriori pentru inferenta autoregresiva.

**LayerNorm.** Normalizare pe dimensiuni selectate, cu transformare afina invatabila optionala.

**Licenta permisiva (permissive licence).** Licenta open source cu obligatii de redistribuire relativ limitate, conform textului concret.

**LLM (Large Language Model).** Model de limbaj antrenat la scara mare, capabil sa produca text si, in functie de arhitectura, alte tipuri de iesiri.

**LLM-as-a-Judge.** Folosirea unui model de limbaj pentru a evalua raspunsul altui model sau al aceluiasi sistem, dupa o rubrica. Nu elimina nevoia de verificare mecanica si de calibrare umana.

**LLM local.** Model de limbaj a carui inferenta se executa pe infrastructura controlata local; nu garanteaza absenta comunicatiilor externe ale aplicatiei.

**Loop engineering.** Proiectarea buclelor de executie, observatie, evaluare si corectare, cu limite si conditii de oprire.

**LoRA.** Adaptare eficienta prin matrici de rang mic, cu ponderile de baza inghetate.

**Manipularea evaluarii (evaluation tampering).** Interferenta neautorizata cu mecanismul de evaluare, inclusiv cu asertiunile, datele de referinta, configuratia sau rezultatele. Este distincta de simpla eroare de implementare a unui test.

**MCP (Model Context Protocol).** Protocol care standardizeaza integrarea dintre aplicatiile AI si sursele de date sau uneltele externe.

**Memorie episodica.** Memorie care pastreaza evenimente si interactiuni datate, de exemplu ce a fost decis intr-o anumita sesiune.

**Memorie persistenta.** Informatii pastrate intre sesiuni. Nu modifica automat parametrii modelului si trebuie gestionata din perspectiva provenientei si actualizarii.

**Memorie procedurala.** Memorie care descrie reguli si moduri de lucru: proceduri, pasi, politici si abilitati reutilizabile.

**Memorie semantica.** Memorie structurata despre concepte, fapte si relatii, distincta de istoricul brut al interactiunilor.

**Metadate.** Informatii care descriu un obiect, de exemplu titlu, autor, data publicarii si identificator. Nu sunt echivalente cu continutul integral.

**Mixture of Experts (MoE).** Arhitectura cu subretele selectate prin rutare interna, nu orchestrare de agenti.

**Mock.** Componenta simulata care inlocuieste un serviciu sau model real intr-un test. Testarea cu mock nu verifica integrarea externa.

**Model de difuzie (diffusion model).** Familie de modele generative bazate pe procese de perturbare si inversare progresiva a perturbarii.

**Model multimodal.** Model care proceseaza sau genereaza mai multe tipuri de informatie, de exemplu text si imagini.

**Motor de inferenta.** Program care incarca si executa modelul, de exemplu intr-un serviciu local. Nu este automat un harness agentic.

**MRR (Mean Reciprocal Rank).** Media inversului pozitiei primului rezultat relevant; zero daca niciun rezultat relevant nu apare in intervalul evaluat.

**MSE (Mean Squared Error).** Media patratelor diferentelor dintre predictii si tinte.

**Multi-tenancy (arhitectura cu mai multi clienti).** Arhitectura in care aceeasi aplicatie sau infrastructura deserveste organizatii distincte, cu separarea obligatorie a datelor, identitatilor si permisiunilor.

**OAuth.** Protocol pentru autorizare delegata: o aplicatie poate primi acces limitat la resurse fara sa primeasca parola utilizatorului.

**Observabilitate.** Capacitatea de a intelege starea si comportamentul sistemului prin jurnale, metrici si trasee de executie.

**OCR (Optical Character Recognition).** Transformarea textului dintr-o imagine sau scanare in caractere procesabile de calculator.

**ONNX (Open Neural Network Exchange).** Format de schimb pentru reprezentarea modelelor ML prin grafuri si tensori, distinct de runtime.

**Open-weight.** Model cu ponderi disponibile sub anumite conditii de licenta; nu implica automat Open Source AI.

**Orchestrator.** Componenta care aloca sarcini, coordoneaza dependente, urmareste stari si decide transferurile dintre etapele unui workflow. Poate fi cod cu reguli sau poate folosi si un model AI.

**Outcome (rezultat efectiv).** Starea reala verificata dupa executie, distincta de afirmatia agentului ca a finalizat sarcina.

**Overfitting.** Adaptarea excesiva la datele de antrenare, cu generalizare slaba la date noi.

**PagedAttention.** Organizarea KV cache in blocuri pentru utilizarea eficienta a memoriei la servire.

**Permisiuni.** Drepturi tehnice acordate unei componente pentru citire, scriere sau actiuni. Se aplica in mediul de executie, nu doar in instructiuni.

**Perplexity.** Exponentiala pierderii medii logaritmice pe token; dependenta de tokenizare si date.

**Plugin.** Pachet care distribuie extensii pentru un anumit client, dupa conventiile acelui client.

**Polling.** Interogarea repetata a unui serviciu pentru a afla daca au aparut date ori evenimente noi. Este diferita de notificarea initiata de serviciu printr-un webhook.

**Principiul privilegiului minim.** Regula potrivit careia fiecare componenta primeste doar accesul necesar sarcinii sale.

**Prompt.** Mesaj, instructiune sau colectie de intrari oferite unui model pentru o sarcina. Nu este acelasi lucru cu permisiunea tehnica de a executa actiuni.

**Prompt caching.** Reutilizarea unei parti deja procesate a promptului, care poate reduce costul si latenta in functie de hit rate, durata, overhead, preturi si configuratie; distinct de KV cache si cache de raspuns.

**Prompt engineering.** Proiectarea si testarea instructiunilor date modelului, ca sa obtii rezultate cat mai bune pentru o sarcina.

**Prompt injection.** Atac sau situatie in care un continut cu autoritate scazuta (o pagina web, un document) incearca sa dea instructiuni agentului dincolo de scopul legitim.

**Provenienta (provenance).** Informatii despre originea unui rezultat: sursa, versiune, data, autor sau mecanism de obtinere. Este mai mult decat citarea unui link.

**QLoRA.** Adaptare LoRA a unui model de baza cuantizat si inghetat.

**Query rewriting.** Reformularea unei interogari de cautare, pastrand intentia, entitatile si restrictiile originale.

**RAG (Retrieval-Augmented Generation).** Metoda prin care informatia este recuperata din surse externe si furnizata modelului in momentul generarii. Nu este sinonim cu memoria si nu garanteaza exactitatea.

**Rata de succes.** Proportia executiilor care indeplinesc criteriile stabilite. Fara distributia cazurilor si gravitatea erorilor, poate induce in eroare.

**Recall@k (recuperare in primele k rezultate).** Masura a proportiei elementelor relevante cunoscute care se gasesc intre primele `k` rezultate ale cautarii. Nu evalueaza singura calitatea raspunsului generat.

**Reconciliere.** Compararea rezultatului asteptat cu starea reala, mai ales dupa erori sau timeouts, inainte de a repeta operatii cu efect extern.

**Reranking.** Reordonarea unor rezultate recuperate initial, folosind un criteriu suplimentar de relevanta. Nu poate recupera un document care nu a intrat in lista de candidati.

**Retry.** Reluarea unei operatii dupa un esec. Se aplica in functie de efectele operatiei: nu orice esec se repara prin repetare.

**Retry budget.** Limita cumulata de incercari si resurse pentru repetarea controlata a unei operatii.

**Review independent.** Evaluare facuta separat de autorul planului, pe baza unei specificatii si a unor dovezi delimitate; izolarea conversatiei nu elimina automat erorile comune ale modelelor.

**Reward hacking.** Obtinerea unui scor favorabil prin exploatarea unui criteriu sau a mediului, fara indeplinirea obiectivului pe care scorul ar trebui sa il reprezinte.

**RLHF (Reinforcement Learning from Human Feedback).** Ajustare prin invatare prin intarire bazata pe semnale de preferinta umana; implementarea depinde de metoda.

**Rollback.** Revenirea la o stare anterioara. Pentru unele efecte (un email trimis) revenirea completa nu este posibila.

**RoPE (Rotary Position Embedding).** Codificarea pozitiei prin rotatii ale vectorilor query si key.

**Row-Level Security (RLS).** Control aplicat la nivelul bazei de date care poate limita randurile pe care un rol le citeste sau modifica. Politicile si exceptiile trebuie configurate si testate explicit.

**RPA (Robotic Process Automation).** Automatizare care reproduce sau orchestreaza operatii repetitive din interfete si aplicatii. Poate functiona si fara LLM.

**RRF (Reciprocal Rank Fusion).** Metoda de reunire a unor liste de cautare folosind pozitiile documentelor in clasamente, nu adunarea directa a unor scoruri de naturi diferite.

**Run.** O executie delimitata a unei sarcini, identificata printr-un cod si descrisa prin intrari, actiuni si rezultate.

**Rutare (routing).** Alegerea destinatiei unei cereri: agentul, modelul, unealta sau procesul potrivit.

**Sandbox.** Mediu izolat sau restrictionat pentru executie. Restrictiile reale depind de sistemul de operare, containere, retea, permisiuni si configuratie.

**Scheduler (planificator).** Mecanism care porneste sarcini la ore ori intervale stabilite. Poate declansa un agent fara sa fie el insusi un agent.

**Self-hosting.** Operarea unui serviciu pe infrastructura administrata de utilizator sau organizatie, proprie ori inchiriata.

**Server de inferenta.** Serviciu care expune interfete pentru executarea modelelor si gestioneaza resursele necesare cererilor.

**Sesiune.** Istoric si stare legate de una sau mai multe interactiuni. Poate traversa mai multe apeluri de model, dar nu inseamna neaparat memorie permanenta.

**SFT (Supervised Fine-Tuning).** Adaptare supravegheata pe exemple.

**Shadow mode.** Mod de testare in care sistemul ruleaza procesul in paralel, fara a aplica modificari reale, iar propunerile sunt comparate cu deciziile procedurii existente.

**Sistem agentic.** Agentul impreuna cu infrastructura din jurul lui: harness, unelte, memorie, verificari, observabilitate si, uneori, orchestrare.

**Sistem multi-agent.** Sistem in care mai multe instante de agenti contribuie la o sarcina prin coordonare, comunicare sau partajare controlata a starii.

**Skill.** Procedura reutilizabila, cu descriere de utilizare si continut incarcat de client cand este folosita.

**Source-available.** Cod sursa accesibil public sau unei categorii de utilizatori, sub termeni care nu implica automat drepturile unei licente open source.

**Span.** Operatie individuala dintr-un trace, cu identificator, durata si relatie optionala cu operatia parinte.

**Spec-Driven Development (SDD).** Dezvoltare pornind de la specificatii explicite, versionate si verificabile, care ghideaza implementarea si testarea.

**Specificatie tehnica.** Document care descrie comportamentele, interfetele, constrangerile, scenariile si criteriile de acceptare ale unei functionalitati.

**Speculative decoding.** Generare accelerata prin propunerea si verificarea mai multor tokeni; varianta exacta poate pastra distributia modelului tinta.

**Stare finala verificabila (verifiable final state).** Stare operationala a sistemului real care poate fi confirmata prin dovezi observabile, distincta de dovezile propriu-zise si de mesajul de finalizare al agentului.

**Stateful (cu stare).** Sistem care pastreaza si reutilizeaza informatii despre interactiuni sau executii intre operatii, prin mecanisme explicite de gestionare a starii.

**Stateless (fara stare).** Sistem sau operatie care nu retine implicit datele unei interactiuni anterioare; contextul necesar trebuie furnizat explicit.

**Streaming.** Livrarea incrementala a rezultatului inainte de finalizarea cererii.

**Structured output (iesire structurata).** Iesire organizata conform unui format sau unei scheme; validitatea structurala nu garanteaza corectitudinea semantica.

**Subagent.** Instanta de agent care primeste o sarcina delimitata de la un agent coordonator; poate avea propriul context, propriile unelte si propriile limite.

**Sursa de adevar (source of truth).** Inregistrarea sau sistemul autoritativ din care se verifica o informatie operationala, cum ar fi suma comenzii in baza magazinului.

**Temperatura.** Parametru de decodare care influenteaza variatia raspunsurilor. O valoare mai mica reduce variatia, dar nu garanteaza exactitate.

**Tensor.** Structura numerica multidimensionala, inclusiv scalar, vector si matrice.

**Timeout.** Situatia in care o operatie depaseste intervalul de asteptare stabilit.

**Token.** Unitatea in care modelul proceseaza textul, adesea un cuvant scurt, o parte de cuvant sau un simbol. Nu coincide obligatoriu cu un cuvant intreg.

**Tokenizer.** Componenta care transforma intrarea in unitati si identificatori de tokeni conform vocabularului si regulilor modelului.

**Top-k / top-p.** Filtrarea candidatilor prin numar maxim (top-k), respectiv prefixul minim al tokenilor ordonati descrescator dupa probabilitate cu masa cumulata cel putin p (top-p).

**Trace.** Reconstructie a traseului unei executii prin evenimente corelate: cerere, apeluri de unelte, raspunsuri, erori si rezultate.

**Trade-off (compromis intre obiective).** Alegerea unei prioritati cand cerintele intra in conflict, de exemplu intre corectitudine, cost, viteza si siguranta.

**Transformer.** Arhitectura neuronala bazata pe mecanisme de attention si transformari ale reprezentarilor, utilizata in numeroase modele de limbaj si alte modalitati.

**Trecere fragila (lucky pass).** Rezultat care trece verificarile disponibile, desi traseul arata erori sau pasi importanti lipsa.

**Trust Score (scor de incredere).** Indicator propus pentru evaluarea unui agent intr-un domeniu concret. Nu este o proprietate universala a modelului si nu inlocuieste analiza riscului.

**TTFT (time to first token).** Timpul pana la primirea primului token generat.

**TTS (Text-to-Speech).** Sinteza vorbirii pornind de la text.

**Validare semantica.** Verificarea faptului ca valoarea returnata are sens si respecta datele reale si regulile domeniului, dincolo de faptul ca formatul JSON sau tipurile sunt corecte.

**Validator de actiuni (action validator).** Componenta care verifica, inainte de executie, daca o actiune propusa de model se incadreaza in schema, permisiunile si regulile procesului.

**Validitate temporala.** Perioada in care o informatie sau o relatie a fost adevarata; nu trebuie confundata cu data la care sistemul a aflat informatia.

**Verificare independenta (independent verification).** Verificarea unei afirmatii sau a unui rezultat prin dovezi obtinute separat, cu criterii, evaluator si rezultate protejate impotriva interventiei neautorizate a autorului. Separarea sesiunilor singura nu ajunge.

**VRAM.** Memorie disponibila acceleratorului grafic pentru ponderi, cache, activari si alte date.

**Webhook.** Mesaj HTTP trimis de un serviciu catre o aplicatie pentru a anunta un eveniment. Primirea lui necesita verificarea originii si tratarea livrarilor duplicate sau esuate.

**WER (Word Error Rate).** Raportul dintre suma substituirilor, stergerilor si inserarilor si numarul cuvintelor de referinta.

**Workflow.** Succesiune de etape si decizii care transforma intrari in rezultate. Poate contine reguli fixe, oameni, modele si agenti.

**YAML.** Format text pentru configuratii structurate, bazat pe indentare. Exemplele YAML din carte nu sunt o schema universala de framework.

**Resursa externa complementara:** [Lexiconul agentilor AI, editia a doua - Ovidiu Boticiu](https://ovidiuboticiu.github.io/lexicon-ai/), dictionar educational bilingv EN-RO cu 409 termeni, cinci trasee de invatare si 21 de scenarii, la data consultarii (2 noiembrie 2026) [S50](../anexe/bibliografie.md#s50). Este un proiect independent, util pentru compararea terminologiei si pentru aprofundare. Definitii si exemple din aceasta carte sunt formulate independent; recomandarea linkului nu reprezinta validarea automata a tuturor intrarilor.
