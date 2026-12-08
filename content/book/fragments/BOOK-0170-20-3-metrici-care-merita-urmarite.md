### 20.3. Metrici care merita urmarite

**Rata de succes verificata**, nu doar rata de raspuns. **Timpul pana la rezultatul acceptat**, nu doar timpul primei iesiri. **Costul pe sarcina acceptata**, nu doar costul unui apel. **Frecventa interventiilor umane**, **numarul de retry-uri**, **erorile critice** si **timpul de recuperare** sunt indicatori utili. Un model mai ieftin care produce multe reparatii poate ajunge mai scump pe rezultatul final.

Costul pe sarcina acceptata = costul total al tuturor rularilor din perioada masurata (inclusiv esecuri, reincercari, corectii, verificare si costuri de infrastructura alocate explicit) impartit la numarul sarcinilor distincte acceptate si verificate. Daca acest numar este zero, indicatorul este nedefinit, nu zero. Raportam separat numarul total de sarcini, rata de acceptare si defectele.

