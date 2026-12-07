### 2.9. Fine-tuning, LoRA si QLoRA

Fine-tuning modifica parametri pe baza unor date si a unui obiectiv de antrenare. Este o optiune pentru adaptarea unui comportament, dar nu un substitut automat pentru acces la documentatie actuala. Inaintea lui, merita evaluate instructiunile, exemplele si RAG.

LoRA ingheata matricea de baza W si antreneaza o corectie de rang mic, de forma BA, de obicei cu un factor de scalare. Pentru W de dimensiune 4096 x 4096 si rang r=8, matricele A si B contin impreuna 65.536 parametri, comparativ cu 16.777.216 in W (aproximativ 0.39%). Calculul se refera la o singura matrice adaptata, nu la totalul modelului sau la consumul integral de memorie. QLoRA foloseste o baza cuantizata inghetata si adaptoare LoRA antrenabile. Efectele asupra calitatii se masoara pe seturi separate, inclusiv sarcini vechi, pentru a observa regresiile. [S65, S66].

Mixture of Experts (MoE) foloseste rutare interna catre anumite subretele de experti, de regula pentru fiecare token. Nu inseamna mai multi agenti care negociaza sarcini. Parametrii activati la un pas si numarul total de parametri sunt marimi distincte; memoria necesara nu poate fi dedusa doar din parametrii activi. [S67].

Pretraining-ul si post-training-ul au obiective diferite. Supervised fine-tuning (SFT) adapteaza modelul folosind exemple de comportament dorit. Datele conversationale necesita un sablon de chat compatibil cu modelul; unele implementari permit calculul pierderii doar pe tokenii raspunsului. RLHF poate folosi preferinte umane pentru antrenarea unui model de recompensa si optimizarea ulterioara a politicii. DPO (Direct Preference Optimization) optimizeaza preferinte exprimate prin perechi preferat/respins fata de un model de referinta, fara antrenarea separata a unui reward model in formularea standard. Aceste abordari nu sunt pasi obligatorii pentru toate LLM-urile. [S96, S97, S98].

Experimentul LoRA din cursul Hysen Labs a raportat schimbarea identitatii unui asistent, dar si transferul nedorit al limbii raspunsului si o eroare noua la o intrebare despre HTTP. Nu rezulta ca o anumita proportie de parametri antrenati este sigura. Evaluam modelul de baza si cel adaptat pe sarcini tinta, limbi diferite si sarcini anterioare. Salvam revizia modelului de baza, tokenizerul, sablonul de chat, configuratia adaptorului si provenienta datelor autorizate. [S60].


