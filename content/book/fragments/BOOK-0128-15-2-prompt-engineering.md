### 15.2. Prompt engineering

Intrebarea lui: **Cum formulez instructiunile?** Stabilesti rolul, scopul, exemplele, formatul si conditiile de raspuns. Un prompt mai bun poate reduce ambiguitatea, dar nu aduce date actuale si nici posibilitatea de executie. Termenul s-a raspandit odata cu modelele generative accesibile publicului; practica de a formula si testa intrari e mai veche decat denumirea [S04].

Exemplu: in loc de "fa o analiza buna", ceri compararea a trei variante dupa cost, risc si timpul de implementare, pe baza surselor indicate.

Fisiere precum AGENTS.md pot organiza instructiunile persistente ale unui proiect software: comenzi de build si test, zone editabile, conventii si operatii care necesita aprobare. Ordinea de incarcare si precedenta depind de unealta. Instructiunile sunt context, nu sandbox: restrictiile reale se aplica prin permisiuni, izolare, protectia ramurilor si verificari CI. Nu includem parole sau chei API. [S99].

