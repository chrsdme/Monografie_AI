### 17.13. Evalueaza rezultatul si traseul

Un patch poate trece testul dupa mai multe actiuni inutile sau poate contine schimbari in afara cererii. Verifica ce trebuia sa ramana intact si leaga fiecare parte a diff-ului de brief. AgentLens studiaza rulari care trec testele dupa un traseu fragil. ARCTIC analizeaza intentia si abaterile din diff. Studiul despre supraeditare testeaza necesitatea unor modificari prin rerulare dupa eliminarea lor. Concluziile depind de sarcina si de ceea ce acopera testele [S133, S134, S147].

Pentru un test comparativ, fixeaza revizia, datele, runtime-ul, resursele, timeout-ul si versiunea clientului. Noteaza daca un esec vine din infrastructura. Daca evaluezi de mai multe ori, raporteaza distributia si numarul de incercari. Anthropic descrie cum variaza evaluarile de coding cand variaza mediul. O evaluare buna spune si ce nu a masurat [S148, S149, S150].

