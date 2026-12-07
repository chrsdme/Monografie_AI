### 7.5. Unelte care doar citesc si unelte care schimba lumea

Cautarea documentelor nu e acelasi lucru cu stergerea lor. Citirea unei facturi e altceva decat emiterea unei plati. Intr-un sistem controlat, fiecare unealta are un nume clar, o schema pentru argumente, permisiuni minime si rezultate usor de inspectat. Pentru actiunile cu efecte ireversibile sau financiare ai nevoie de aprobari si verificari in plus.

Exemplu: `draft_email(recipient, body)` poate salva o ciorna fara sa o trimita. `send_email(recipient, body)` produce un efect in lumea reala. Chiar daca ambele apeleaza acelasi model pentru text, riscul operational nu e acelasi.

Un contract de unealta trebuie sa fie inteligibil si pentru model, si pentru programul care il verifica. Numele indica operatia concreta; descrierea explica in ce situatii se foloseste si cand nu; parametrii au tipuri, valori permise si limite. De exemplu, o unealta read_invoice(invoice_id) returneaza datele strict necesare si un identificator de sursa, nu intreaga baza de date. Un raspuns de eroare controlat poate contine un cod precum NOT_FOUND sau INVALID_ARGUMENT si indicatii sigure de remediere. Nu expunem exceptii brute, secrete ori cai interne. Restrictiile declarate in schema nu inlocuiesc validarea si autorizarea pe server. Masuram separat selectarea uneltei, validitatea argumentelor si rezultatul operatiunii. [S10, S77].

