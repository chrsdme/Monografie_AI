### 19.2. Idempotenta: de ce conteaza enorm

Daca o unealta care citeste vremea e apelata de doua ori, costul poate creste, dar efectul extern e mic. Daca o functie de transfer financiar e apelata de doua ori, poti avea doua plati. **Idempotenta** este proprietatea prin care efectul intentionat asupra sistemului al repetarii aceleiasi operatii este acelasi ca dupa o singura executie. Raspunsul si logurile pot diferi; aceasta nu garanteaza livrarea sau executia exact o data. [S84]. O tehnica este un identificator unic al operatiei, verificat de serviciul care aplica modificarea.

Daca starea unei operatii sensibile e necunoscuta dupa un timeout, procesul interogheaza intai sistemul, ca sa vada daca efectul exista deja. Reincercarea oarba e periculoasa.

**Idempotenta nu este acelasi lucru cu deduplicarea de business.** Doua cereri distincte pot avea chei diferite dar pot viza aceeasi rambursare. Identificam intentia financiara autorizata printr-un identificator persistent al operatiei de business (cu parametrii aprobati), separat de identificatorii de transport. Rezervam atomic operatia, prin constrangere de unicitate si tranzactie sau alt mecanism echivalent. Rambursarile partiale legitime trebuie identificate distinct si limitate cumulativ la suma eligibila. Un simplu check urmat de scriere nu este atomic. [S53, S84].

