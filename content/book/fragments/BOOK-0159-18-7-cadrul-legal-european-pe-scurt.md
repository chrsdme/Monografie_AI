### 18.7. Cadrul legal european, pe scurt

Daca sistemul tau se adreseaza utilizatorilor din Uniunea Europeana, Regulamentul (UE) 2024/1689 privind inteligenta artificiala (AI Act) este relevant. Calendarul lui s-a modificat de curand, deci ia in calcul doar surse oficiale. In linii mari: regulamentul a intrat in vigoare la 1 august 2024, interdictiile se aplica din 2 februarie 2025, obligatiile pentru modelele de uz general din 2 august 2025, iar regulile de transparenta de la articolul 50 si aplicarea lor de catre autoritati din 2 august 2026 [S31]. Pachetul "AI Omnibus", intrat in vigoare la 27 iulie 2026, a mutat termenele pentru anumite sisteme cu risc ridicat: la 2 decembrie 2027 pentru cele din Anexa III si la 2 august 2028 pentru cele din Anexa I [S32].

Aceasta sectiune este o orientare, nu consultanta juridica. Pentru un produs real, verifica textul in vigoare si, la nevoie, cere avizul unui jurist. Si un sfat de metoda: leaga fiecare cerinta legala de un control tehnic pe care il poti arata (jurnal, aprobare, evaluare), ca sa poti demonstra ce ai facut, nu doar ce ai intentionat.

**Date personale: de la colectare la stergere.** Protectia datelor este distincta de AI Act. Pentru date personale supuse GDPR in UE, articolele 5 si 17 trateaza limitarea stocarii si dreptul la stergere, cu conditii si exceptii [S118]. In UK, ghidurile ICO explica faptul ca nu exista o durata universala de retentie si ca datele din backup trebuie puse in afara utilizarii atunci cand stergerea imediata nu este fezabila [S114, S115]. Defineste scopul si temeiul prelucrarii, minimizeaza datele trimise modelului si documenteaza furnizorii si destinatarii, inclusiv politicile lor de retentie si stergere.

Un document personal poate genera text OCR, fragmente, embeddings, indexuri vectoriale si lexicale, rezumate, memorie de agent, cache, trace-uri, exporturi, replici si backup-uri. Stergerea originalului nu dovedeste ca derivatii au disparut. Leaga obiectele prin identificatori de provenienta (document, subiect si tenant, cu acces controlat); nu presupune ca vectorii nu mai sunt date personale.

**Flux de stergere verificabil (model de proiectare):**

1. Autentifica solicitantul, verifica dreptul si domeniul cererii, apoi suspenda utilizarea datelor vizate pentru a preveni reaparitia lor in indexuri.
2. Inventariaza obiectele prin provenienta; sterge sau restrange accesul conform temeiului aplicabil in stocarea sursa, derivate, memorie, indexuri, cache, loguri si exporturi. Actualizeaza replicile si cere actiunea necesara furnizorilor, unde se aplica.
3. Invalideaza cache-urile si reindexeaza daca motorul nu garanteaza eliminarea efectiva. Verifica procesele asincrone: o sarcina veche nu trebuie sa recreeze datele sterse.
4. Pentru backup-uri care nu pot fi modificate selectiv, limiteaza accesul si utilizarea pana la expirare, documenteaza termenul si aplica din nou registrul minimal de stergeri inainte de restaurarea serviciului in productie. Testeaza procedura printr-o restaurare izolata. Nu confunda aceasta masura cu stergerea fizica imediata.
5. Inregistreaza stari distincte: solicitare primita, date active sterse, actiuni externe in asteptare, backup in afara utilizarii sau expirat, exceptie legala ori esec. Pastreaza numai dovezile necesare, cu retentie proprie. Nu declara "sters peste tot" fara dovezi pentru fiecare destinatie.

**Test de acceptare:** foloseste o persoana fictiva si un document cu identificator unic, executa ingestie, recuperare, logare si backup de test, apoi stergere. Verifica imposibilitatea recuperarii in cautare lexicala/vectoriala, memorie, cache si exporturi si lipsa reaparitiei dupa restaurare. Un rezultat negativ al unei singure cautari nu dovedeste eliminarea fizica. Daca datele au fost folosite la antrenarea unui model, stergerea din RAG nu le elimina automat din ponderi; solicita evaluare separata. Acest flux este ilustrativ, nu o certificare de conformitate.

