### 22.11. Un traseu de invatare care produce dovezi

Nu exista un numar universal de ore dupa care cineva este pregatit sa construiasca un sistem agentic. Ritmul depinde de experienta, sarcina si complexitatea integrarii. In schimb, putem verifica progresul prin rezultate concrete:

1. **Model si format:** o cerere clara si un raspuns structurat, verificat pe cateva cazuri.
2. **Unealta si date reale:** un apel de API cu timeout, validare si comportament la eroare.
3. **Workflow determinist:** un proces cu trigger, conditii, jurnal si varianta de recuperare.
4. **RAG:** un set mic de documente si intrebari pentru care putem verifica atat recuperarea, cat si raspunsul.
5. **Agent cu autonomie limitata:** o bucla cu unelte permise, buget, oprire si dovada starii finale.
6. **Evaluare si securitate:** teste normale, perturbari, cazuri adversariale si revizuire umana pentru actiuni sensibile.

Pentru fiecare proiect, pastreaza un README cu problema, datele folosite, limitele, scenariile testate, esecurile observate si modificarile facute. O demonstratie care arata si unde greseste este mai utila pentru invatare decat o lista lunga de framework-uri instalate.

Capacitatile care raman valabile chiar daca se schimba modelele sunt formularea problemei, programarea de baza, lucrul cu surse, verificarea rezultatelor, comunicarea si intelegerea riscului. Nu rezulta de aici ca o anumita profesie va disparea sau ca un curs garanteaza angajarea.

Un proiect final trebuie sa poata fi reconstruit de altcineva. Pastram versiuni ale dependentelor, date de test autorizate, comenzi exacte, configuratii fara secrete, limite si dovezi de executie. O persoana care nu cunoaste proiectul poate incerca reproducerea folosind numai documentatia. Marcam rezultatele nereproductibile si nu confundam un prototip local cu un serviciu pregatit de productie. [S60].

