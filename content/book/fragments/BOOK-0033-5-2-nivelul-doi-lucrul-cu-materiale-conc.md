### 5.2. Nivelul doi: lucrul cu materiale concrete

Acum adaugi un fisier: "Citeste aceste 30 de facturi si gaseste furnizorii si termenele de plata". Modelul poate extrage informatiile, dar tu trebuie sa verifici calitatea scanarii, valorile numerice si eventualele pagini lipsa. O imagine cu text neclar poate duce la interpretari gresite. Pentru campurile financiare importante, rezultatul se valideaza cu sursa.

Intr-un proiect tehnic, echivalentul e analiza unei erori din log sau compararea a doua configuratii. AI-ul poate accelera intelegerea. Explicatia generata nu inlocuieste insa faptul observabil: comanda rulata, eroarea reala, versiunea sistemului.

Materialele pot fi si audio. ASR (automatic speech recognition) sau STT transforma vorbirea in text, iar TTS transforma textul in vorbire sintetizata. Un asistent vocal modular poate folosi captarea audio, detectarea activitatii vocale, ASR, modelul sau agentul si TTS. Modelele speech-to-speech pot integra altfel aceste etape. Separarea componentelor permite masurarea si inlocuirea lor independenta.

Pentru transcriere folosim WER (word error rate): (S + D + I) / N, unde S sunt substituirile, D stergerile, I inserarile, iar N numarul de cuvinte din transcrierea de referinta, pentru N > 0. De exemplu, doua substituiri, o stergere si trei inserari la 100 de cuvinte dau WER 6%. WER poate depasi 100% daca apar multe inserari. Stabilim regulile de normalizare inainte de comparatie, inclusiv diacritice, numere si punctuatie. Pentru limba romana testam accente, zgomot, nume proprii si trecerea intre romana si engleza. WER nu masoara naturaletea sintezei TTS; aceasta necesita criterii precum inteligibilitate, pronuntie, latenta si evaluare umana. Folosim voci autorizate, iar o actiune sensibila dictata este confirmata separat. [S106, S107].

