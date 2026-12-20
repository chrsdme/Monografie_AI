# 3. Unde folosim un model: browser, aplicatie, CLI, API si infrastructura locala

## 3.1. Browserul: poarta de intrare obisnuita

Pentru un incepator, cel mai simplu e un chatbot in browser. Scrii intrebarea, adaugi eventual un fisier si primesti un raspuns. Interfata se ocupa de autentificare, de afisarea conversatiei si, unde exista, de accesul la unelte. Merge bine pentru explicatii, redactare, idei, rezumate si experimente fara operatii sensibile.

Limita: ce vezi pe ecran nu arata toata arhitectura din spate. Aplicatia poate alege un model, poate comprima istoricul, poate tine fisierele in spatii separate si poate impune reguli de utilizare. Sa nu presupui ca istoricul afisat este exact ce primeste modelul la fiecare cerere.

## 3.2. Aplicatia instalata si CLI-ul

O aplicatie desktop poate oferi acces comod la fisiere, notificari sau alte functii ale sistemului, in limitele permisiunilor. **CLI** vine de la *command-line interface*, adica o interfata controlata prin comenzi text. Un CLI pentru lucrul cu AI poate citi proiecte, rula teste si modifica fisiere. Dar CLI nu inseamna "model local". Multe CLI-uri folosesc modele gazduite in cloud.

Diferenta care conteaza nu e culoarea terminalului, ci ce poate face aplicatia. Doar genereaza text, sau poate folosi unelte? Poate scrie fisiere? Poate rula comenzi? Cere confirmare? Pastreaza un jurnal? Putem reveni la versiunea de dinainte?

## 3.3. API-ul: modelul devine o piesa dintr-un alt program

**API** este o interfata prin care un program cere functii de la un alt serviciu. In loc sa scrii tu intr-un browser, propria ta aplicatie trimite o cerere catre un model si primeste un raspuns. Asa se construiesc asistenti pentru clienti, procesatoare de documente sau servicii de analiza. Modelul nu capata acces la calculatorul tau. Programul decide ce trimite, ce primeste si ce are voie sa se execute.

Un exemplu: un site trimite modelului mesajul unui utilizator si trei articole de suport. Modelul propune un raspuns, iar programul il poate verifica, afisa sau trimite spre aprobare. La fiecare pas, programul ramane raspunzator de controlul accesului si de actiunile finale.

## 3.4. Rularea locala, pe scurt

Unele modele pot rula pe echipamente proprii cu ajutorul unui **motor de inferenta**. llama.cpp, Ollama si vLLM sunt exemple din aceasta categorie, cu roluri si moduri de lucru diferite. Motorul incarca modelul, face calculul si poate expune un API. Hardware-ul, formatul greutatilor, memoria si configuratia limiteaza ce poti rula. Uneori merge pe CPU, alteori pe GPU sau pe hardware specializat.

Aplicatia sau harness-ul nu trebuie sa fie pe aceeasi masina cu motorul. Un program local poate apela un model din cloud. Invers, un agent pornit de pe alt calculator poate folosi un model servit de masina ta. Fiecare varianta schimba costurile, confidentialitatea, latenta si munca de administrare.

## 3.5. Trei intrebari practice

Cand alegi cum folosesti AI-ul, intreaba-te: **ce date trimit**, **ce operatii vreau sa se execute** si **cine raspunde cand ceva merge prost**. Pentru o intrebare de istorie ajunge un chatbot. Pentru un script care muta fisiere ai nevoie de acces controlat si de jurnal. Pentru o aplicatie care lucreaza cu date sensibile, conteaza termenii serviciului, cat timp se pastreaza datele si restrictiile legale.

Nu atribuim performante absolute unor produse. Capacitatile, planurile si modelele se schimba des. Produsele pe care le dam ca exemplu sunt repere, nu recomandari pe termen lung.

## 3.6. Infrastructura locala: greutati, memorie si servire

Un model open-weight are ponderi disponibile in conditiile licentei sale. Aceasta eticheta nu implica automat libertatea de redistribuire, accesul la datele de antrenare sau conformitatea cu definitia Open Source AI a OSI. Verifica licenta modelului, codului si materialelor separat. [S68](../anexe/bibliografie.md#s68).

Cuantizarea reduce precizia unor reprezentari numerice. Limita teoretica pentru ponderile unui model de 7 miliarde de parametri este 14 GB la 16 biti si 3.5 GB la 4 biti (unitati zecimale). In practica apar metadate, scale de cuantizare, buffere, activari si KV cache. In plus, nu toate tensorele sunt obligatoriu stocate la aceeasi precizie. Un fisier care incape in VRAM nu garanteaza ca modelul poate servi contextul si concurenta dorite.

GGUF este un format de stocare pentru tensori si metadate ale modelelor, nu o metoda de cuantizare. Un server de inferenta incarca modelul si gestioneaza cererile, memoria si planificarea executiei. Ollama si vLLM sunt exemple de instrumente cu obiective operationale diferite; compatibilitatea depinde de model, backend si hardware. CUDA este platforma de calcul paralel NVIDIA, nu o cerinta universala pentru inferenta locala. [S69](../anexe/bibliografie.md#s69), [S70](../anexe/bibliografie.md#s70).

**Licenta este o conditie de adoptare, nu o caracteristica de performanta.** Licentele permisive, precum MIT si Apache-2.0, permit in general integrarea in produse inchise, dar trebuie respectate conditiile specifice. Apache-2.0 include o licenta explicita de brevet, cerinte privind notificarile si prevederi despre terminarea licentei de brevet; nu acorda in general drepturi asupra marcilor. Licentele copyleft permit inclusiv activitati comerciale, insa pot impune obligatii privind sursa corespunzatoare a operelor acoperite. Sectiunea 13 a AGPL-3.0 cere, pentru o versiune modificata care permite interactiunea de la distanta prin retea, oferirea sursei corespunzatoare utilizatorilor care interactioneaza astfel. Nu este o interdictie generala de a oferi un serviciu comercial si nu inseamna automat publicarea intregului produs. Separarea in procese sau containere nu stabileste singura daca exista o opera derivata. [S100](../anexe/bibliografie.md#s100), [S101](../anexe/bibliografie.md#s101), [S102](../anexe/bibliografie.md#s102).

Source-available inseamna ca sursa poate fi consultata, dar termenii pot restrictiona redistribuirea, utilizarea comerciala sau oferirea serviciului. Vizibilitatea codului nu este suficienta pentru conformitatea cu definitia Open Source. Verificam separat licenta codului, ponderilor, datelor, vocilor si celorlalte resurse; consemnam versiunea exacta a licentei si scenariul de utilizare. Pentru un produs comercial cu dependente copyleft sau termeni restrictivi, limitele obligatiilor necesita analiza juridica specifica. [S100](../anexe/bibliografie.md#s100), [S109](../anexe/bibliografie.md#s109), [S110](../anexe/bibliografie.md#s110), [S111](../anexe/bibliografie.md#s111).

ONNX (Open Neural Network Exchange) este un format de reprezentare a modelelor prin grafuri de operatori, tensori si metadate. Un runtime compatibil executa graful; exportul, versiunea setului de operatori (opset), formele dinamice si suportul hardware trebuie verificate. Un export ONNX nu garanteaza accelerarea sau echivalenta numerica cu modelul original. [S105](../anexe/bibliografie.md#s105).

Self-hosting inseamna ca operezi tu serviciul, pe un calculator propriu ori pe infrastructura inchiriata si administrata de tine. Nu este sinonim cu rularea offline, gratuitatea sau confidentialitatea. Un model local poate face apeluri externe prin harness, iar telemetria, conectorii si backup-urile pot transfera date. Verificam fluxurile de date, regulile de retea, actualizarile, autentificarea si restaurarea copiilor de siguranta. [S112](../anexe/bibliografie.md#s112).

## 3.7. Streaming si finalizarea unei cereri API

Streaming permite aplicatiei sa afiseze fragmente inainte de terminarea generarii. Nu garanteaza reducerea duratei totale. Separam timpul pana la primul token (TTFT) de timpul total si ritmul generarii. Fragmentele pot contine text incomplet, date structurate partiale sau argumente de unealta incomplete. Aplicatia acumuleaza si valideaza mesajul complet inainte de orice actiune externa; nu executa un JSON fragmentar. Daca conexiunea se intrerupe, starea trebuie sa ramana explicit incompleta. Verificam formatul de evenimente, contorizarea tokenilor si semnalele de finalizare in documentatia API-ului folosit. [S59](../anexe/bibliografie.md#s59), [S60](../anexe/bibliografie.md#s60).


## 3.8. Prima sesiune intr-un repository

Ai nevoie de un terminal, Git, Python 3 si acces la unul dintre cele doua servicii. Pentru inceput, alege un singur client. Pe Linux sau macOS urmeaza instalarea oficiala pentru [Codex CLI](https://developers.openai.com/codex/cli) ori [Claude Code](https://code.claude.com/docs/en/quickstart). Pe Windows foloseste sectiunea dedicata din acelasi ghid. De exemplu, Claude Code documenteaza `winget install Anthropic.ClaudeCode` pentru Windows unde WinGet este disponibil. In WSL instalezi clientul din terminalul distributiei Linux. Comenzile si optiunile de autentificare se schimba, asa ca verifica ghidul valabil pentru versiunea ta [S121](../anexe/bibliografie.md#s121), [S122](../anexe/bibliografie.md#s122).

Pe Linux sau macOS, instalatoarele oficiale pornesc cu una dintre comenzile de mai jos. Ruleaza doar comanda clientului ales.

```sh
curl -fsSL https://chatgpt.com/codex/install.sh | sh
curl -fsSL https://claude.ai/install.sh | bash
```

Exemplul de mai jos foloseste un dosar demonstrativ din [repository-ul cartii](https://github.com/chrsdme/Monografie_AI/tree/main/examples/harness_lab). Copiaza continutul acelui dosar intr-un director nou, in afara repo-ului cartii. Deschide terminalul in noul director. Ruleaza doar linia cu clientul ales.

```text
git --version
python --version
codex --version
claude --version
```

Pe unele instalari Linux executabilul Python 3 se numeste `python3`. Pe Windows poti folosi `py -3` daca acesta este lansatorul instalat. Inlocuieste `python` si in comanda de verificare. Initializarea de mai jos presupune ca directorul este nou. Daca Git cere identitate pentru commit, seteaza local `user.name` si `user.email` cu valorile pe care vrei sa le asociezi acestui exercitiu.

```sh
git init
git add README.md docs/runbook.md check_readme.py
git commit -m "Record the exercise baseline"
python check_readme.py
```

Verificarea initiala trebuie sa iasa cu codul 1: README trimite la o cale care nu exista. Porneste `codex` sau `claude` din acelasi director si urmeaza autentificarea din client. Pentru prima cerere spune: "Citeste README si spune-mi ce document incearca sa deschida. Arata-mi calea din repo care exista. Lasa fisierele asa cum sunt." In shell, `git status --short` trebuie sa ramana gol.

A doua cerere e mica: "Corecteaza numai destinatia linkului din README. Arata-mi diff-ul si ruleaza `python check_readme.py`." Verifica rezultatul din terminalul tau.

```sh
git status --short
git diff
python check_readme.py
```

Astepti un singur fisier modificat, o singura destinatie schimbata si codul de iesire 0. Pastreaza diff-ul daca trece. Daca vrei sa refaci exercitiul si ai salvat orice schimbare proprie din acest fisier, `git restore README.md` revine la copia urmarita. Capitolul 10 foloseste exercitiul ca punct de pornire. In Anexa B gasesti configurarea pe client.
