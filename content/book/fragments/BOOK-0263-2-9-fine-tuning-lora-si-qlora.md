### 2.9. Fine-tuning, LoRA si QLoRA

Fine-tuning modifica parametri pe baza unor date si a unui obiectiv de antrenare. Este o optiune pentru adaptarea unui comportament, dar nu un substitut automat pentru acces la documentatie actuala. Inaintea lui, merita evaluate instructiunile, exemplele si RAG.

LoRA ingheata matricea de baza W si antreneaza o corectie de rang mic, de forma BA, de obicei cu un factor de scalare. Pentru W de dimensiune 4096 x 4096 si rang r=8, matricele A si B contin impreuna 65.536 parametri, comparativ cu 16.777.216 in W (aproximativ 0.39%). Calculul se refera la o singura matrice adaptata, nu la totalul modelului sau la consumul integral de memorie. QLoRA foloseste o baza cuantizata inghetata si adaptoare LoRA antrenabile. Efectele asupra calitatii se masoara pe seturi separate, inclusiv sarcini vechi, pentru a observa regresiile. [S65, S66].

Mixture of Experts (MoE) foloseste rutare interna catre anumite subretele de experti, de regula pentru fiecare token. Nu inseamna mai multi agenti care negociaza sarcini. Parametrii activati la un pas si numarul total de parametri sunt marimi distincte; memoria necesara nu poate fi dedusa doar din parametrii activi. [S67].


