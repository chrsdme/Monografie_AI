### 17.12. Modelul ca evaluator: cum verificam verificatorul

Un LLM-as-a-judge poate compara raspunsuri cu o rubrica, dar produce si el erori. Evaluatorul poate favoriza raspunsuri mai lungi, anumite pozitii intr-o comparatie sau stiluri apropiate de propriile rezultate. Calibrarea cere exemple etichetate independent de oameni, separarea setului de reglare de cel de test, inversarea ordinii in comparatii si raportarea dezacordurilor. [S73].

Exemplu ilustrativ: daca evaluatorul si omul sunt de acord la 90 din 100 de cazuri, acordul brut este 90%, nu precizia universala a evaluatorului. Daca doar doua exemple reprezinta erori grave si ambele sunt ratate, acordul brut ascunde esecul critic. Raportam rezultatele pe categorii si pastram verificari deterministe pentru cerinte verificabile in cod.

Un exemplu educational arata de ce trebuie citit si numitorul: in experimentul raportat de Hysen Labs, evaluatorul a fost de acord cu etichetele autorului in 36 din 36 de cazuri, dar numai doua raspunsuri erau gresite. Rezultatul descrie acest set si aceste etichete, nu demonstreaza o capacitate generala de 100% de a identifica erori. Pregatim separat exemple gresite intentionat, exemple partial corecte si variante corecte care nu coincid textual cu raspunsul de referinta. Masuram erorile de acceptare si de respingere pe categorii. [S81].

Pe langa erorile de calibrare, evaluam robustetea la instructiuni incluse in raspunsul candidatului. Materialul evaluat nu poate schimba rubrica sau autoritatea evaluatorului. Un LLM nu decide singur promovarea: verdictul se bazeaza pe dovezi independente si, pentru criterii sensibile sau neclare, revizuire umana. Vezi 17.11 si C.7.


