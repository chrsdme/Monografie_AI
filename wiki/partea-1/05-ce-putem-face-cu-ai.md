# 5. Ce putem face cu AI si cum creste dificultatea

## 5.1. Nivelul unu: explicatii si continut

Un chatbot poate explica un concept, corecta un text, transforma notite intr-un raport, propune structura unui proiect sau ajuta la invatarea unei limbi. E o utilizare **asistata**: omul formuleaza problema, analizeaza rezultatul si decide ce pastreaza. Nu se executa neaparat nimic in alte sisteme.

Gandeste-te la o firma mica. Proprietarul cere "Explica-mi diferenta dintre o factura si o chitanta" si primeste raspunsul direct. Daca cere "Scrie un email politicos unui client care a uitat de plata", modelul redacteaza mesajul. Numele, suma si data tot trebuie verificate de un om.

## 5.2. Nivelul doi: lucrul cu materiale concrete

Acum adaugi un fisier: "Citeste aceste 30 de facturi si gaseste furnizorii si termenele de plata". Modelul poate extrage informatiile, dar tu trebuie sa verifici calitatea scanarii, valorile numerice si eventualele pagini lipsa. O imagine cu text neclar poate duce la interpretari gresite. Pentru campurile financiare importante, rezultatul se valideaza cu sursa.

Intr-un proiect tehnic, echivalentul e analiza unei erori din log sau compararea a doua configuratii. AI-ul poate accelera intelegerea. Explicatia generata nu inlocuieste insa faptul observabil: comanda rulata, eroarea reala, versiunea sistemului.

Materialele pot fi si audio. ASR (automatic speech recognition) sau STT transforma vorbirea in text, iar TTS transforma textul in vorbire sintetizata. Un asistent vocal modular poate folosi captarea audio, detectarea activitatii vocale, ASR, modelul sau agentul si TTS. Modelele speech-to-speech pot integra altfel aceste etape. Separarea componentelor permite masurarea si inlocuirea lor independenta.

Pentru transcriere folosim WER (word error rate): (S + D + I) / N, unde S sunt substituirile, D stergerile, I inserarile, iar N numarul de cuvinte din transcrierea de referinta, pentru N > 0. De exemplu, doua substituiri, o stergere si trei inserari la 100 de cuvinte dau WER 6%. WER poate depasi 100% daca apar multe inserari. Stabilim regulile de normalizare inainte de comparatie, inclusiv diacritice, numere si punctuatie. Pentru limba romana testam accente, zgomot, nume proprii si trecerea intre romana si engleza. WER nu masoara naturaletea sintezei TTS; aceasta necesita criterii precum inteligibilitate, pronuntie, latenta si evaluare umana. Folosim voci autorizate, iar o actiune sensibila dictata este confirmata separat. [S106](../anexe/bibliografie.md#s106), [S107](../anexe/bibliografie.md#s107).

## 5.3. Nivelul trei: unelte si rezultate verificabile

Urmatorul pas e conectarea la unelte: cautare, calculator, calendar, fisiere, baze de date sau alte programe. Agentul nu mai raspunde doar din textul primit. Poate cere o informatie actuala sau poate executa o operatie aprobata. Profilul de risc se schimba din temelii. O propozitie gresita se corecteaza usor. O comanda care sterge date cere controale mai serioase.

## 5.4. Nivelul patru: procese care se repeta

Cand aceeasi sarcina apare in fiecare saptamana, merita discutata automatizarea. De exemplu, in fiecare vineri se strang facturile noi, se compara cu registrul si se genereaza o lista de verificare. Daca regulile sunt clare, un workflow prestabilit poate fi de ajuns. Nu e nevoie de un agent autonom doar ca sa pari modern.

## 5.5. Nivelul cinci: sisteme de lucru

Cand apar mai multe tipuri de sarcini, dependente, verificari si decizii conditionate, poti proiecta un sistem cu agenti specializati si orchestrare. La acest nivel ai nevoie de competente in plus: modelarea procesului, permisiuni, tratarea erorilor, evaluare si observabilitate. Le introducem pe rand, ca sa nu sari peste niciun nivel.

**Intrebarea corecta nu este "ce poate face AI-ul, in general?", ci "care parte din problema noastra se poate verifica, ce unelte ii putem da si cat risc acceptam?".**
