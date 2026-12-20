### 3.8. Prima sesiune intr-un repository

Ai nevoie de un terminal, Git, Python 3 si acces la unul dintre cele doua servicii. Pentru inceput, alege un singur client. Pe Linux sau macOS urmeaza instalarea oficiala pentru [Codex CLI](https://developers.openai.com/codex/cli) ori [Claude Code](https://code.claude.com/docs/en/quickstart). Pe Windows foloseste sectiunea dedicata din acelasi ghid. De exemplu, Claude Code documenteaza `winget install Anthropic.ClaudeCode` pentru Windows unde WinGet este disponibil. In WSL instalezi clientul din terminalul distributiei Linux. Comenzile si optiunile de autentificare se schimba, asa ca verifica ghidul valabil pentru versiunea ta [S121, S122].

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

