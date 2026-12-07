### 14.7. Concurenta, paralelismul si izolarea

**Concurenta** inseamna gestionarea mai multor sarcini aflate in progres. **Paralelismul** inseamna executie simultana reala. Un singur serviciu poate gestiona zece sesiuni concurente si totusi sa genereze raspunsurile pe rand, daca resursele nu permit altfel. Numarul instantelor active nu e acelasi cu numarul de procese, de modele incarcate sau de GPU-uri.

Cand doi dezvoltatori AI modifica aceleasi fisiere, apar conflicte. De aceea folosim spatii de lucru separate, ramuri de versiune, reguli de integrare si teste pe rezultatul combinat. Daca sase instante scriu fiecare cod corect in izolare, rezultatul integrat poate totusi sa nu mearga. Evaluarea sistemului trebuie sa includa si pasul acesta.

Concurenta trebuie limitata la fiecare resursa, nu doar la numarul de agenti. Un worker poate folosi la randul sau mai multe fire de executie in biblioteca de calcul, iar mai multe procese pot multiplica numarul lor. Daca toate cererile de embedding sau reranking concureaza pentru acelasi CPU, creste riscul de suprasolicitare si cozi lungi. Masuram utilizarea, latenta si debitul inainte de a alege limite de fire, semafoare, batching sau un serviciu de inferenta separat. Un lock care serializeaza accesul intr-o implementare poate rezolva o problema locala, dar nu este o solutie universala pentru orice masina. [S80].

