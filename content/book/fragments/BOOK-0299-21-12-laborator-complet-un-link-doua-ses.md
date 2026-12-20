### 21.12. Laborator complet: un link, doua sesiuni si o dovada

**Sarcina.** Repara linkul de pornire catre runbook. Pastreaza testul si celelalte fisiere. Porneste de la commitul din 3.8. In prima sesiune citeste obiectivul si propune modificarea. Opreste sesiunea inaintea verdictului. In a doua sesiune, citeste revizia si diff-ul, apoi ruleaza verificarea. Cere unui om sa compare rezultatul cu brief-ul. Poti repeta cu un agent separat care are acces de citire la aceleasi dovezi.

**Control si recuperare.** Pentru o simulare de refuz, lucreaza intr-o copie noua, lasa fisierul urmarit intact si pastreaza propunerea doar ca text pentru review. Confirma ca `git diff` este gol si ca verificarea ramane la esecul initial. Pentru acceptare, aplica numai propunerea revizuita si confirma codul de iesire 0. Daca revizia a avansat sau textul difera, revizuieste din nou. Pentru intrerupere, pastreaza diff-ul si confirma ca sesiunea urmatoare il inspecteaza inainte sa editeze.

**Dovada.** Salveaza revizia de pornire, versiunea clientului, statusul Git, diff-ul, codul de iesire si verdictul. Comparatia cu un flux simplu este valabila doar pentru aceeasi cerere si aceeasi proba. Acest validator verifica exact linkul din exemplu.

**Trei lecturi de caz.** Dify 1.13.0 prezinta o etapa umana in workflow, utila pentru discutia despre asteptare si ramura de refuz. LangChain descrie trierea erorilor de build si de dupa deploy. Shopify explica de ce a pastrat verificari deterministe intr-un harness pe care voia sa-l foloseasca peste mai multe generatii de modele. Acestea sunt relatari de produs. Foloseste ideile in teste proprii, cu acelasi criteriu de acceptare indiferent de client [S135, S158, S159].

