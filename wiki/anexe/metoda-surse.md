# Anexa D. Metoda de studiu si utilizarea responsabila a surselor

O lucrare educationala despre AI imbatraneste repede daca amesteca principiile generale cu descrierea unor functii comerciale trecatoare. De aceea merita sa pastrezi in Markdown data accesarii, titlul sursei si legatura dintre afirmatie si documentatie. Cand un furnizor isi schimba platforma, actualizezi exemplele, nu rescrii toata arhitectura conceptuala.

Ca sa inveti gradual, poti urma un ciclu repetabil: citesti o definitie, o reformulezi cu cuvintele tale, incerci un exemplu mic, observi un esec, identifici sursa cauzei si notezi ce s-a schimbat. Articolele practice despre baze personale de cunostinte sustin ideea de a pastra surse, versiuni si rezultate reutilizabile [S21](../anexe/bibliografie.md#s21). Ghidul UNESCO pentru AI generativ in educatie si cercetare insista, la randul lui, pe utilizarea responsabila si pe pastrarea controlului uman asupra invatarii [S24](../anexe/bibliografie.md#s24). Nu ai nevoie de o colectie uriasa de documente. O nota bine verificata valoreaza mai mult decat douazeci de linkuri uitate.

O varianta aplicata la securitate porneste de la un buletin oficial, trece printr-o sursa de context si se incheie cu un raport scurt care separa vulnerabilitatea, produsul afectat, verificarea si masura recomandata. Metoda e ilustrata in ghiduri educationale despre studiul CVE-urilor si al advisories [S25](../anexe/bibliografie.md#s25). In aceasta carte devine un exemplu general despre provenienta si verificabilitate, nu un curs separat de securitate cibernetica.

**Ce nu includem ca dovezi.** Nu preluam procente de crestere a productivitatii din brosuri fara sa cunoastem esantionul, contextul si metodologia. Nu transformam etichetele de marketing in taxonomii stiintifice. Nu copiem instructiuni comerciale asociate unui produs doar pentru ca sunt prezentate ca reteta universala. Cand folosim materiale ale furnizorilor, extragem mecanismele generalizabile, le verificam pe cat se poate in alte surse si notam limitele. Comunicatele si paginile de proiect cu cifre le citim cu lista de intrebari din sectiunea 21.6.

**Cum marcam ce stim si ce nu.** In text, o afirmatie legata de o sursa poarta trimiterea [Sxx]. O inferenta a autorului, adica o concluzie care nu apare ca atare in sursa, este formulata cu verbe precum "poate", "de regula" sau "in practica". Informatiile care se schimba repede (versiuni de protocol, termene legale, preturi) poarta data consultarii in bibliografie si trebuie reverificate inainte de folosire.


# Anexa E. Istoricul editiilor

## E.1. Informatii despre lucrare

- **Titlu:** De la conversatia cu AI la sisteme agentice verificabile.
- **Autor:** chrsdme.
- **Editia curenta:** 1.3.7, 25 decembrie 2026 (editia precedenta: 1.3.6).
- **Licenta:** MIT. Reutilizarea trebuie sa respecte conditiile licentei din depozit.
- **Versiunea web:** https://chrsdme.github.io/Monografie_AI/
- **Sursa editabila:** https://github.com/chrsdme/Monografie_AI
- **Citare recomandata:** chrsdme (2026), *De la conversatia cu AI la sisteme agentice verificabile*, editia 1.3.7, 25 decembrie 2026, https://chrsdme.github.io/Monografie_AI/.

Fisierul Markdown este sursa unica. Pagina web si PDF-ul se genereaza din aceeasi revizie, ca sa afiseze aceeasi editie si aceeasi data.

## E.2. Changelog 1.0 la 1.1

**Rescriere.** Intregul text a fost rescris pentru un ritm mai natural: fraze si paragrafe de lungimi diferite, explicatii cu analogii si exemple, citate scurte din surse primare. Continutul tehnic s-a pastrat acolo unde era corect.

**Corectat**

- Numerotarea: sectiunile 8.7, 8.8 si 9.7, care lipseau, au fost completate cu continut nou; numerotarea este acum continua in toata lucrarea.
- Greseli de scriere: "Instruciuni" (6.3), "un incantatie" (6.1), `linkuri_surze` (B.3), "ejecutarilor" (glosar).
- Introducerea Partii V descria "doua proiecte"; acum precizeaza ca sunt patru studii simulate si o sectiune cu cazuri publice reale.
- Afirmatia "95% dintre facturile standard", fara sursa, a fost inlocuita cu o formulare fara cifra.
- OWASP: editiile 2025 si 2026 ale listei LLM sunt citate separat (Excessive Agency este LLM06:2025 in prima si LLM03:2026 in a doua).
- Figurile: toate cele opt sunt numerotate (Figura 1 pana la Figura 8) in ordinea aparitiei, cu legenda unica si trimitere in text. Exemplul din Figura 6 a fost aliniat cu textul (3 clase, 7 instante).
- Glosarul: ordine alfabetica reala si termeni noi.
- Bibliografie: linkul MCP (S07) actualizat la pagina de arhitectura; linkul OpenTelemetry (S12) la depozitul oficial de conventii; intrarea S19 desfacuta de linkul secundar; intrarea S22 separata in doua surse; o sursa comerciala necitata in text (S26 in editia 1.0) a fost eliminata, iar numerotarea surselor este acum continua, S01 pana la S40.
- Nota despre "sase PDF-uri furnizate" a fost inlocuita cu o declaratie neutra despre materialele personale nepublicate folosite drept context.

**Adaugat**

- Sectiuni noi: 8.7 (masurarea unui sistem RAG), 8.8 (GraphRAG si limitele RAG simplu), 9.7 (cinci tipare de workflow), 18.7 (cadrul legal european), 20.5 (parghii concrete de cost), 21.6 (cum citim un caz cu cifre: Raleigh si Cordoba), Anexa E.
- Completari punctuale: starea protocolului MCP si donarea lui catre Linux Foundation (7.4), protocolul A2A (14.5), evaluari de capabilitate si de regresie, `pass@k` si `pass^k`, interval Wilson si regula celor trei (cap. 17), computer use (18.3), reluarea nodurilor in LangGraph (19.3), diferente de tokenizare intre limbi (20.1), prompt caching (20.5).
- Front matter cu autor, licenta, adresa web si adresa sursei.
- Cuprins cu trimiteri functionale in PDF si in versiunea web.

**Neinclus intentionat.** Cifre de performanta si afirmatii din auditurile externe pe care nu le-am putut confirma dintr-o sursa primara accesibila au fost lasate deoparte. Cazurile Raleigh si Cordoba apar doar ca exemple de lectura critica, nu ca dovada a eficientei unor solutii.

## E.3. Notita despre editia 1.0

Editia 1.0 (13 octombrie 2026) ramane in istoricul depozitului. Daca ai citat-o, referinta ramane valida; numerotarea sectiunilor din 1.1 este insa diferita acolo unde au fost completate golurile.

## E.4. Modificari de la editia 1.1 la 1.2

Aceasta sectiune descrie modificarile introduse dupa editia 1.1. E.2 pastreaza separat istoricul 1.0 -> 1.1; descrierea editiilor anterioare nu trebuie rescrisa.

**Clarificari si completari**

- Capitolul 1: exemple despre reguli versus modele, clarificarea tokenilor, relatia dintre machine learning, deep learning, generativ si multimodal, si distinctia model/aplicatie/sistem. Sectiunea 1.4 ramane pastrata.
- Capitolul 6: noua sectiune 6.7 despre Intent Engineering, cu obiective, limite, dovezi si criterii de succes.
- Capitolul 12: trimitere de la contractul agentului la intentia operationala.

**Exemple si studii de caz**

- Capitolul 21: 21.7 compara automatizarea, workflow-ul AI si agentul in cazul unor rambursari fictive de 62/350 RON; 21.8 prezinta cercetarea YouTube si productia editoriala cu doi agenti; 21.9 compara arhitecturile si autonomia.
- Pseudocod, configuratii YAML, contract de predare, aprobari, escalari si limite impuse de aplicatie. Simulatorul Python asociat si cele opt teste lucreaza cu date fictive: nu efectueaza plati si nu publica videoclipuri.
- Anexa B: sablonul B.8 pentru o specificatie de intentie, explicit ilustrativ.

**Dictionar, surse si publicare**

- Anexa A: completari ale glosarului pentru studiile practice si Intent Engineering; trimitere la lexiconul independent EN-RO al lui Ovidiu Boticiu, fara copierea definitiilor sale.
- Bibliografie: sursele S41-S44 pentru Intent Engineering, cu distinctii intre precedente tehnice, proiecte open-source si articole comerciale.
- Wiki si PDF: legaturi intre 6.7, 21.7, 21.8 si B.8, cu verificarea cuprinsului si a destinatiilor interne.
- Platforma: feedback public prin Tally si generarea automata a wiki-ului si PDF-ului din sursa Markdown, dupa integrarea modificarilor in `main`.

**Limite:** exemplele nu sunt integrari de productie; nu atribuim Intent Engineering castiguri de performanta care nu au fost demonstrate.


## E.5. Modificari de la editia 1.2 la 1.2.1

- **Origine:** commitul `4c5601a8c6cb`; mesaj: Fix release archive test after automatic changelog increment.
- Publicare si verificari: modificari ale instrumentelor si pipeline-ului.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.6. Modificari de la editia 1.2.1 la 1.2.2

- **Origine:** commitul `5a98ea9d964d`; mesaj: example file for facebook posting.
- Actualizare a materialelor proiectului.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.7. Modificari de la editia 1.2.2 la 1.2.3

- **Origine:** commitul `f30a95f6baf2`; mesaj: Fix duplicate/stale PDF archive PRs after concurrent merges.
- Publicare si verificari: modificari ale instrumentelor si pipeline-ului.
- Materiale suplimentare: actualizari in directorul docs.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.8. Modificari de la editia 1.2.3 la 1.2.4

- **Origine:** commitul \`9e2e0265ffef\`; mesaj: Prevent duplicate archive PRs while edition is awaiting review.
- Publicare si verificari: modificari ale instrumentelor si pipeline-ului.
- Materiale suplimentare: actualizari in directorul docs.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.9. Modificari de la editia 1.2.4 la 1.2.5

- **Origine:** commitul `3f5c0ea7fabb`; mesaj: Fix homepage changelog link and audit all generated site navigation.
- Continutul monografiei: modificari ale sursei Markdown canonice.
- Documentatia web: pagini sau legaturi actualizate.
- Publicare si verificari: modificari ale instrumentelor si pipeline-ului.
- Materiale suplimentare: actualizari in directorul docs.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.10. Modificari de la editia 1.2.5 la 1.2.6

- **Origine:** commitul `2940a6bb43a4`; mesaj: Fix authorized Studio release on main.
- Publicare si verificari: modificari ale instrumentelor si pipeline-ului.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.11. Modificari de la editia 1.2.6 la 1.2.7

- **Origine:** commitul `9810b2e408bb`; mesaj: Fix inherited Studio TOC CI authorization.
- Publicare si verificari: modificari ale instrumentelor si pipeline-ului.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.12. Modificari de la editia 1.2.7 la 1.2.8

- **Origine:** commitul `c7412aa23f88`; mesaj: Fix archive-only classification for real merge history.
- Publicare si verificari: modificari ale instrumentelor si pipeline-ului.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.13. Modificari de la editia 1.2.8 la 1.2.9

- **Origine:** commitul `0e86209f6555`; mesaj: docs: publish Elephant-Goldfish Model article and expand terminology.
- Continutul monografiei: modificari ale sursei Markdown canonice.
- Documentatia web: pagini sau legaturi actualizate.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.14. Modificari de la editia 1.2.9 la 1.2.10

- **Origine:** commitul `dda2e34ad310`; mesaj: docs: actualizare Monografie si Wiki din roadmaps AI 2026 si Lexicon.
- Continutul monografiei: modificari ale sursei Markdown canonice.
- Documentatia web: pagini sau legaturi actualizate.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.15. Modificari de la editia 1.2.10 la 1.2.11

- **Origine:** commitul `07a5e138a55b`; mesaj: fix(studio): reconcile canonical fragments after PR #42.
- Continutul monografiei: modificari ale sursei Markdown canonice.
- Materiale suplimentare: actualizari in directorul docs.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.16. Modificari de la editia 1.2.11 la 1.2.12

- **Origine:** commitul `5bf5e4465c93`; mesaj: docs: integrate Hysen Labs rounds 2 and 3.
- Continutul monografiei: modificari ale sursei Markdown canonice.
- Publicare si verificari: modificari ale instrumentelor si pipeline-ului.
- Materiale suplimentare: actualizari in directorul docs.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.17. Modificari de la editia 1.2.12 la 1.2.13

- **Origine:** commitul `efa5d7a70048`; mesaj: fix(bibliography): support source IDs S100 and beyond.
- Publicare si verificari: modificari ale instrumentelor si pipeline-ului.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.18. Modificari de la editia 1.2.13 la 1.2.14

- **Origine:** commitul `8fe396f0dd17`; mesaj: docs: extend Lexicon coverage and organise the glossary.
- Continutul monografiei: modificari ale sursei Markdown canonice.
- Materiale suplimentare: actualizari in directorul docs.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.19. Modificari de la editia 1.2.14 la 1.2.15

- **Origine:** commitul `c0198182da78`; mesaj: feat(i18n): complete English manuscript draft and bilingual validation.
- Continutul monografiei: modificari ale sursei Markdown canonice.
- Publicare si verificari: modificari ale instrumentelor si pipeline-ului.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.20. Modificari de la editia 1.2.15 la 1.3.0

- **Origine:** commitul `b8dc2de8974d`; mesaj: test(i18n): verify bilingual metadata, mobile/desktop navigation and immutable English PDF archives.
- Continutul monografiei: modificari ale sursei Markdown canonice.
- Documentatia web: pagini sau legaturi actualizate.
- Publicare si verificari: modificari ale instrumentelor si pipeline-ului.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.21. Modificari de la editia 1.3.0 la 1.3.1

- **Origine:** commitul `3f1f41fdb28b`; mesaj: Fix first bilingual publication preflight.
- Publicare si verificari: modificari ale instrumentelor si pipeline-ului.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.22. Modificari de la editia 1.3.1 la 1.3.2

- **Origine:** commitul `b65a65032e93`; mesaj: Audit factual 1.3.1: correct RO/EN information and source precision.
- Continutul monografiei: modificari ale sursei Markdown canonice.
- Documentatia web: pagini sau legaturi actualizate.
- Publicare si verificari: modificari ale instrumentelor si pipeline-ului.
- Materiale suplimentare: actualizari in directorul docs.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.23. Modificari de la editia 1.3.2 la 1.3.3

- **Origine:** commitul `e67092bfdf97`; mesaj: Address first reader feedback in both editions: A2A, intent, privacy and evidence.
- Continutul monografiei: modificari ale sursei Markdown canonice.
- Publicare si verificari: modificari ale instrumentelor si pipeline-ului.
- Materiale suplimentare: actualizari in directorul docs.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.24. Modificari de la editia 1.3.3 la 1.3.4

- **Origine:** commitul `f7f70bfc7b0b`; mesaj: Protect independent evaluation: acceptance criteria, evidence and grader integrity (RO/EN).
- Continutul monografiei: modificari ale sursei Markdown canonice.
- Materiale suplimentare: actualizari in directorul docs.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.25. Modificari de la editia 1.3.4 la 1.3.5

- **Origine:** commitul `c7f522f38389`; mesaj: Full text audit remediation (22 findings, RO/EN)  edition 1.3.5.
- Continutul monografiei: modificari ale sursei Markdown canonice.
- Publicare si verificari: modificari ale instrumentelor si pipeline-ului.
- Materiale suplimentare: actualizari in directorul docs.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.26. Modificari de la editia 1.3.5 la 1.3.6

- **Origine:** commitul `9debb4aea644`; mesaj: Monografie AI 1.3.6  ghid practic RO/EN pentru agent harnesses.
- Continutul monografiei: modificari ale sursei Markdown canonice.
- Documentatia web: pagini sau legaturi actualizate.
- Publicare si verificari: modificari ale instrumentelor si pipeline-ului.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.


## E.27. Modificari de la editia 1.3.6 la 1.3.7

- **Origine:** commitul `e1c7813a84e1`; mesaj: Refresh the bilingual reading interface and restore 11 pt book PDFs.
- Continutul monografiei: modificari ale sursei Markdown canonice.
- Documentatia web: pagini sau legaturi actualizate.
- Publicare si verificari: modificari ale instrumentelor si pipeline-ului.
- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat.
