### 4.5. Cum reducem contextul fara sa pierdem deciziile importante

Trei strategii sunt des folosite: selectezi informatiile relevante, rezumi istoricul si recuperezi din surse externe doar cand e nevoie. Prima reduce zgomotul. A doua economiseste spatiu, dar poate sterge detalii importante sau poate introduce erori. A treia lasa documentele sa intre in joc atunci cand devin relevante. Niciuna nu merge bine fara verificare.

Un rezumat operational bun contine starea curenta, deciziile aprobate, sursele, lucrurile nerezolvate si urmatorii pasi. Nu transforma o presupunere in fapt doar pentru ca a fost repetata de mai multe ori. Ghidul Anthropic descrie aceeasi tinta: sa gasesti "the smallest set of high-signal tokens that maximize the likelihood of your desired outcome" [S03]. De aici a ajuns **context engineering** o preocupare centrala in construirea agentilor.

Un rezumat poate pastra o concluzie, dar poate pierde dovada sau dependentele ei. Inainte de a compacta istoricul, pastram separat mesajele de control, identificatorii de operatii in curs si rezultatele instrumentelor care trebuie asociate apelurilor lor. Nu stergem arbitrar cate un mesaj dintr-un schimb de apel si rezultat. Daca refacem contextul dintr-un rezumat, marcam ce este confirmat, ce este inferenta si ce trebuie recitit din sursa. Politica depinde de interfata API, iar aplicatia poate pastra starea in afara modelului. [S88].

