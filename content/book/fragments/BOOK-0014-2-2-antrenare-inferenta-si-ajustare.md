### 2.2. Antrenare, inferenta si ajustare

**Antrenarea** e procesul scump in care parametrii modelului se ajusteaza pe date. **Inferenta** inseamna folosirea unui model deja antrenat pentru o cerere. Cand vorbesti cu un chatbot, in mod obisnuit faci inferenta: greutatile modelului nu se rescriu la fiecare mesaj. **Fine-tuning** inseamna o antrenare suplimentara, pe date si obiective specifice. Nu trebuie confundat cu adaugarea unui document in conversatie si nici cu faptul ca aplicatia isi aminteste o preferinta de-a ta.

Un exemplu: ii dai modelului manualul unei centrale termice si el raspunde pe baza paginilor primite. Asta nu inseamna ca a fost reantrenat. Daca sistemul salveaza manualul intr-o baza de documente si il aduce inapoi la intrebarea urmatoare, ai construit un mecanism de recuperare a informatiei, nu un model nou.

Nu toate modelele generative sunt modele de limbaj autoregresive. Un model de difuzie de tip DDPM invata sa inverseze un proces de adaugare a zgomotului; la generare, porneste de regula din zgomot si construieste progresiv un esantion. Alte familii de modele si alte metode de esantionare folosesc variante ale acestei idei. Nu confundam numarul pasilor de denoising cu numarul tokenilor generati de un LLM. [S104].

