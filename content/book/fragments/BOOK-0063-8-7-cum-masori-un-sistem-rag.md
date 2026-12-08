### 8.7. Cum masori un sistem RAG

Un RAG poate gresi in doua locuri diferite, iar daca masori doar raspunsul final nu vei sti in care. Prima greseala: sistemul aduce fragmentele nepotrivite sau incomplete. A doua: fragmentele sunt bune, dar modelul scrie ceva ce ele nu sustin. Sunt probleme cu cauze diferite si cu remedii diferite.

Lucrarea RAGAS (Es, James, Espinosa Anke si Schockaert, prezentata la EACL 2024) propune evaluarea fara referinte scrise de om pe trei dimensiuni: cat de bine gaseste sistemul pasajele relevante, cat de fidel le foloseste modelul si cat de buna e generarea in sine [S27]. Documentatia actuala a bibliotecii foloseste nume de metrici pe care le vei intalni in practica: *Context Precision*, *Context Recall*, *Faithfulness* si *Response Relevancy* [S27]. Numele si cerintele difera fata de cele din lucrarea initiala. De exemplu, variantele actuale de Context Recall folosesc un raspuns de referinta, contexte de referinta sau identificatori de referinta. Faithfulness masoara sustinerea raspunsului de catre contextul recuperat, nu adevarul independent al acelui context. Verifica definitia si datele necesare in versiunea documentatiei pe care o folosesti.

O regula practica: porneste cu un set mic de intrebari reale (30-50 sunt un inceput rezonabil), adauga pentru fiecare fragmentul care ar trebui sa fie gasit si raspunsul asteptat, apoi masoara separat recuperarea si raspunsul. Metricile calculate de un alt model sunt un ajutor, nu o hotarare finala. Un judecator automat poate gresi, deci verifica manual un esantion din cazurile semnalate.

Un scor de incredere produs de model sau de evaluator nu este automat o probabilitate calibrata de corectitudine. Daca il folosim pentru escalare, masuram calibrarea si erorile pe un set de validare separat, in domeniul concret. Dovezile din surse si verificarile de acceptare raman distincte de incertitudinea declarata. Vezi 17.12 si 21.1.

