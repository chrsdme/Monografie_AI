# 2. Cum produce un LLM un raspuns

## 2.1. De la text la tokeni

Un model de limbaj nu citeste o pagina asa cum o citim noi. Textul e taiat in bucati numite **tokeni**: un cuvant, o parte de cuvant, un semn de punctuatie sau un element dintr-o reprezentare mai complexa. De aceea 1.000 de cuvinte nu inseamna neaparat 1.000 de tokeni. Numarul depinde de limba, de vocabularul modelului si de tipul continutului.

La generare, modelul estimeaza cat de probabil este fiecare token posibil ca urmator. Sistemul alege unul dupa regulile de decodare, il adauga la secventa si o ia de la capat. O temperatura mai mica poate reduce variatia intre raspunsuri, dar nu garanteaza exactitate si nici raspunsuri identice la fiecare rulare. In plus, aplicatia poate adauga unelte, rutare sau postprocesare care schimba rezultatul final.

## 2.2. Antrenare, inferenta si ajustare

**Antrenarea** e procesul scump in care parametrii modelului se ajusteaza pe date. **Inferenta** inseamna folosirea unui model deja antrenat pentru o cerere. Cand vorbesti cu un chatbot, in mod obisnuit faci inferenta: greutatile modelului nu se rescriu la fiecare mesaj. **Fine-tuning** inseamna o antrenare suplimentara, pe date si obiective specifice. Nu trebuie confundat cu adaugarea unui document in conversatie si nici cu faptul ca aplicatia isi aminteste o preferinta de-a ta.

Un exemplu: ii dai modelului manualul unei centrale termice si el raspunde pe baza paginilor primite. Asta nu inseamna ca a fost reantrenat. Daca sistemul salveaza manualul intr-o baza de documente si il aduce inapoi la intrebarea urmatoare, ai construit un mecanism de recuperare a informatiei, nu un model nou.

Nu toate modelele generative sunt modele de limbaj autoregresive. Un model de difuzie de tip DDPM invata sa inverseze un proces de adaugare a zgomotului; la generare, porneste de regula din zgomot si construieste progresiv un esantion. Alte familii de modele si alte metode de esantionare folosesc variante ale acestei idei. Nu confundam numarul pasilor de denoising cu numarul tokenilor generati de un LLM. [S104](../anexe/bibliografie.md#s104).

## 2.3. De unde vine impresia de rationament?

Modelele moderne pot face transformari logice si pot rezolva probleme complicate. Uneori scot planuri coerente, cod care merge si explicatii foarte bune. Capacitatea e reala. Dar asta nu inseamna ca fiecare afirmatie generata a fost verificata cu o sursa externa. Modelul poate formula un raspuns foarte convingator in care apare o data inventata sau o referinta care nu exista.

**Halucinatie** este termenul obisnuit pentru continutul generat care nu e sustinut de fapte sau de datele disponibile. Nu orice greseala e o halucinatie, insa. Modelul poate calcula prost, poate intelege ambiguu o cerinta, poate folosi un document invechit sau poate alege unealta potrivita cu parametri nepotriviti. Diferenta conteaza, pentru ca fiecare tip de greseala se repara altfel.

## 2.4. Ce inseamna comportament probabilistic

Un program clasic pentru `2 + 2` trebuie sa dea `4`, daca a fost implementat corect si intrarile sunt valide. Un model poate explica suma in mai multe feluri. La sarcinile deschise nu exista mereu un singur raspuns acceptabil, deci trebuie sa distingem intre verificarea unei valori exacte si evaluarea unui raspuns liber.

Faptul ca nu exista un singur raspuns nu face greseala imposibila. O analiza de piata poate ajunge la concluzii diferite, dar nu poate inventa volumele de vanzari si apoi sa pretinda ca rezultatul e valid. La aceasta diferenta ne intoarcem cand construim evaluarile.

## 2.5. O mica perspectiva istorica

Cercetarea in AI e mult mai veche decat chatboturile de azi. Pentru arhitecturile de limbaj moderne, un reper este lucrarea *Attention Is All You Need* din 2017, care a introdus arhitectura Transformer si a influentat profund modelele de limbaj de dupa [S01](../anexe/bibliografie.md#s01). Asta nu inseamna ca AI a inceput atunci. Inseamna ca momentul explica o parte din accelerarea de dupa.

**De retinut:** "probabilistic" nu inseamna "la intamplare". Inseamna ca modelul estimeaza si alege iesiri, iar calitatea trebuie judecata dupa sarcina, context si verificari externe.

## 2.6. Cum invata o retea neuronala

O retea neuronala este o functie parametrizata. In antrenare, ea produce predictii, o functie de pierdere masoara abaterea fata de obiectiv, iar un algoritm de optimizare ajusteaza parametrii. Pentru un exemplu simplu, folosim y = wx + b. Daca x = 2, valoarea tinta este 6, w = 1 si b = 0, predictia este 2. Pierderea patratica este 16. Derivata pierderii fata de w este -16, iar fata de b este -8. Un pas de gradient descent cu rata de invatare 0.1 duce la w = 2.6 si b = 0.8. Pentru acest exemplu, noua predictie este 6. Acesta este un calcul ilustrativ cu un singur exemplu, nu dovada ca modelul generalizeaza.

In retelele cu mai multe straturi, backpropagation calculeaza gradientii prin regula lantului; optimizatorul ii foloseste pentru actualizarea parametrilor. Cele doua operatii nu sunt sinonime. Un set separat de validare ajuta la detectarea overfitting-ului: reteaua poate invata foarte bine exemplele de antrenare fara sa se descurce la exemple noi. Un set de test pastrat separat este util pentru evaluarea finala. [S60](../anexe/bibliografie.md#s60), [S61](../anexe/bibliografie.md#s61).

Pentru regresie, MSE (mean squared error) calculeaza media patratelor diferentelor dintre predictii si tinte. In clasificare, cross-entropy penalizeaza probabilitatea mica atribuita clasei corecte: -log(p). La zece clase echiprobabile, pierderea este aproximativ 2,303, o referinta pentru distributia uniforma, nu o valoare initiala obligatorie. PyTorch CrossEntropyLoss primeste logits, nu probabilitati obtinute prin softmax. [S93](../anexe/bibliografie.md#s93).

Un tensor este o structura numerica multidimensionala. Un batch grupeaza exemplele procesate la un pas, iar un epoch reprezinta o parcurgere a setului de antrenare. Dupa calculul predictiei si pierderii, resetam gradientii acumulati anterior daca nu intentionam acumularea, calculam gradientii noi si apelam optimizatorul. Standardizarea caracteristicilor poate facilita optimizarea; parametrii ei se calculeaza doar pe datele de antrenare.

Pentru limitarea overfitting-ului folosim, dupa caz, mai multe date reprezentative, regularizare, dropout si early stopping pe baza validarii. Nu alegem hiperparametrii pe baza setului final de test. Un seed ajuta reproducibilitatea, dar nu garanteaza identitate numerica intre platforme. In experimentul didactic din cursul Hysen Labs despre overfitting, extinderea setului de antrenare a fost mai utila decat unele metode de regularizare, rezultat specific configuratiei testate. [S60](../anexe/bibliografie.md#s60).

## 2.7. De la tokenizare la Transformer

Un tokenizer cu Byte Pair Encoding (BPE) construieste unitati prin imbinarea iterativa a perechilor frecvente. Varianta byte-level porneste de la octeti; BPE nu este obligatoriu byte-level si nici singura metoda de tokenizare. Vocabularul si regulile de segmentare difera intre modele. [S62](../anexe/bibliografie.md#s62).

In Transformer, attention combina reprezentarile in functie de compatibilitatea dintre interogari (Q) si chei (K), folosind valorile (V). Forma clasica este softmax(QK^T / sqrt(d_k)) V. Multi-head attention permite mai multe proiectii in paralel; informatia de pozitie face diferenta dintre ordini de tokeni. Intr-un decoder autoregresiv, masca cauzala impiedica accesul la tokenii viitori in antrenarea predictiei urmatorului token. Nu toate modelele Transformer sunt decodere autoregresive. [S01](../anexe/bibliografie.md#s01).

In timpul pretraining-ului, modelul poate primi ca tinta tokenul urmator dintr-o secventa de antrenare. Cross-entropy penalizeaza probabilitatea scazuta atribuita tintei. Pentru modele autoregresive, perplexity este exponentiala pierderii medii logaritmice pe token, cu logaritm natural. Este utila la comparatii controlate, dar valori obtinute cu tokenizatoare sau distributii de date diferite nu sunt direct comparabile. Perplexitatea mica nu implica factualitate, securitate sau utilitate agentica. [S60](../anexe/bibliografie.md#s60), [S63](../anexe/bibliografie.md#s63).

Blocurile unui Transformer decoder combina frecvent attention cauzala, transformari feed-forward, conexiuni reziduale si normalizare. Feed-forward transforma reprezentarea fiecarui token, iar attention permite schimbul de informatie intre pozitii. Conexiunea reziduala x + f(x) ofera o cale directa gradientului, fara a garanta stabilitatea antrenarii. LayerNorm normalizeaza dimensiunile selectate ale reprezentarii si poate aplica parametri invatabili; iesirea finala nu are obligatoriu media exact zero si varianta unu. [S01](../anexe/bibliografie.md#s01), [S94](../anexe/bibliografie.md#s94).

RoPE (Rotary Position Embedding) introduce pozitia prin rotatii ale componentelor query si key. Produsul scalar al vectorilor rotiti incorporeaza informatia de pozitie relativa. Aceasta metoda nu garanteaza extrapolarea la lungimi nelimitate. [S95](../anexe/bibliografie.md#s95).

## 2.8. Cum selectam tokenul urmator

Modelul produce scoruri numite logits. Softmax le transforma intr-o distributie de probabilitate. Pentru temperatura T > 0, putem aplica softmax(logits / T). O temperatura mica accentueaza diferentele dintre scoruri, una mare le reduce. Greedy decoding selecteaza candidatul cu probabilitate maxima; top-k limiteaza candidatii la k, iar top-p pastreaza cel mai mic prefix de candidati ordonati descrescator dupa probabilitate, cu masa cumulata de cel putin p (inainte de renormalizare). Parametrii exacti si ordinea filtrelor depind de motorul de inferenta.

Exemplu propriu: pentru candidati A, B, C cu probabilitati 0.6, 0.3, 0.1, top-k=2 elimina C. Dupa renormalizare, A are probabilitatea 2/3 si B 1/3. Cu top-p=0.8, primii doi candidati sunt suficienti. Temperatura zero nu garanteaza reproducibilitate bit-cu-bit pe toate platformele: implementarea, hardware-ul si versiunea serviciului conteaza. [S64](../anexe/bibliografie.md#s64).

## 2.9. Fine-tuning, LoRA si QLoRA

Fine-tuning modifica parametri pe baza unor date si a unui obiectiv de antrenare. Este o optiune pentru adaptarea unui comportament, dar nu un substitut automat pentru acces la documentatie actuala. Inaintea lui, merita evaluate instructiunile, exemplele si RAG.

LoRA ingheata matricea de baza W si antreneaza o corectie de rang mic, de forma BA, de obicei cu un factor de scalare. Pentru W de dimensiune 4096 x 4096 si rang r=8, matricele A si B contin impreuna 65.536 parametri, comparativ cu 16.777.216 in W (aproximativ 0.39%). Calculul se refera la o singura matrice adaptata, nu la totalul modelului sau la consumul integral de memorie. QLoRA foloseste o baza cuantizata inghetata si adaptoare LoRA antrenabile. Efectele asupra calitatii se masoara pe seturi separate, inclusiv sarcini vechi, pentru a observa regresiile. [S65](../anexe/bibliografie.md#s65), [S66](../anexe/bibliografie.md#s66).

Mixture of Experts (MoE) foloseste rutare interna catre anumite subretele de experti, de regula pentru fiecare token. Nu inseamna mai multi agenti care negociaza sarcini. Parametrii activati la un pas si numarul total de parametri sunt marimi distincte; memoria necesara nu poate fi dedusa doar din parametrii activi. [S67](../anexe/bibliografie.md#s67).

Pretraining-ul si post-training-ul au obiective diferite. Supervised fine-tuning (SFT) adapteaza modelul folosind exemple de comportament dorit. Datele conversationale necesita un sablon de chat compatibil cu modelul; unele implementari permit calculul pierderii doar pe tokenii raspunsului. RLHF poate folosi preferinte umane pentru antrenarea unui model de recompensa si optimizarea ulterioara a politicii. DPO (Direct Preference Optimization) optimizeaza preferinte exprimate prin perechi preferat/respins fata de un model de referinta, fara antrenarea separata a unui reward model in formularea standard. Aceste abordari nu sunt pasi obligatorii pentru toate LLM-urile. [S96](../anexe/bibliografie.md#s96), [S97](../anexe/bibliografie.md#s97), [S98](../anexe/bibliografie.md#s98).

Experimentul LoRA din cursul Hysen Labs a raportat schimbarea identitatii unui asistent, dar si transferul nedorit al limbii raspunsului si o eroare noua la o intrebare despre HTTP. Nu rezulta ca o anumita proportie de parametri antrenati este sigura. Evaluam modelul de baza si cel adaptat pe sarcini tinta, limbi diferite si sarcini anterioare. Salvam revizia modelului de baza, tokenizerul, sablonul de chat, configuratia adaptorului si provenienta datelor autorizate. [S60](../anexe/bibliografie.md#s60).

Distilarea cunostintelor (knowledge distillation) foloseste un model profesor sau un ansamblu pentru a furniza tinte de antrenare unui model elev. In loc sa invete numai eticheta corecta, elevul poate invata distributia probabilitatilor profesorului sau alte reprezentari. De exemplu, un model compact poate fi antrenat pentru a reproduce comportamentul unui model mai costisitor pe clasificarea tichetelor. Reducerea costului si conservarea calitatii sunt obiective care trebuie masurate, nu rezultate garantate. Distilarea este antrenare; cuantizarea schimba reprezentarea numerica, iar LoRA adapteaza parametri suplimentari. Metodele se pot combina. [S103](../anexe/bibliografie.md#s103).
