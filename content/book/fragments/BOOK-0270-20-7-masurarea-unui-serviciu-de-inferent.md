### 20.7. Masurarea unui serviciu de inferenta

Pentru un serviciu partajat, masuram separat prefill (procesarea intrarii), decode (generarea tokenilor noi), TTFT, ritmul tokenilor si durata completa. Un singur numar de tokeni pe secunda poate ascunde cozi lungi ori performanta slaba la concurenta. Raportam medianele si percentilele de latenta, lungimea intrarii si iesirii, modelul, precizia, hardware-ul si numarul de cereri concurente. Comparam configuratii cu acelasi set de sarcini si verificam calitatea, nu doar viteza. [S70].

Batching permite procesarea mai multor cereri impreuna, dar poate schimba latenta individuala. Un gateway de modele poate gestiona autentificarea, rutarea, limitele si contorizarea; nu este acelasi lucru cu serverul care efectueaza calculele. Rutarea spre un model mai ieftin trebuie conditionata de rezultatele evaluarii si de limitele de securitate si confidentialitate, nu doar de pretul per token.


