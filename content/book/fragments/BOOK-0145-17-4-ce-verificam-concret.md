### 17.4. Ce verificam, concret

Pentru o sarcina operationala, evaluarea ar trebui sa separe: **corectitudinea rezultatului**, **corectitudinea apelurilor de unelte**, **respectarea regulilor**, **gestionarea erorilor**, **calitatea raportarii incertitudinii** si **consumul de resurse**. Un raspuns corect obtinut printr-un acces neautorizat nu e un succes. Un raspuns partial, care recunoaste lipsa datelor, poate fi preferabil unei afirmatii complete, dar inventate.

Poti combina mai multe tipuri de verificatori. **Validatoarele deterministe** compara valori, scheme si reguli fixe. **Evaluatorii bazati pe modele** ajuta la aprecierea calitatii textelor sau a coerentei, dar pot avea propriile erori si prejudecati. **Oamenii** revizuiesc cazurile cu miza mare, cu ambiguitati sau cu efecte care nu se pot masura automat.

Mai e o nuanta care scuteste de multe frustrari. Ghidul Anthropic observa ca, pentru a nu pedepsi inutil creativitatea, e adesea mai bine sa notezi "what the agent produced, not the path it took" [S33]. Verifici rezultatul si regulile de siguranta, nu ca agentul a urmat exact traseul pe care ti l-ai imaginat tu.

Un criteriu obligatoriu trebuie sa ramana sub controlul evaluatorului autorizat, nu al agentului evaluat. Altfel nici testul determinist nu poate sustine verdictul. Distinge testele de dezvoltare, pe care workerul le poate propune si modifica, de testele protejate de acceptare. Pentru arhitectura si riscul de reward hacking, vezi sectiunea 17.11; pentru controalele de acceptare ale evaluatorului, vezi Anexa C.7.

