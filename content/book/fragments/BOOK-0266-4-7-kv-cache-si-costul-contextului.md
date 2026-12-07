### 4.7. KV cache si costul contextului

La generarea autoregresiva, KV cache retine tensorii cheie si valoare pentru tokenii deja procesati. Astfel, motorul nu trebuie sa-i recalculeze pentru fiecare token nou. Nu este memorie semantica si nu este acelasi lucru cu un mecanism comercial de facturare pentru prefixe reutilizate.

Pentru o arhitectura standard, o estimare simplificata a memoriei cache pentru o secventa este: 2 x numar_straturi x numar_tokeni x numar_capete_KV x dimensiune_cap x octeti_per_element. De exemplu, 32 de straturi, 4096 de tokeni, 8 capete KV, dimensiune 128 si 2 octeti per element inseamna 536.870.912 octeti (512 MiB). Concurenta, alocarea, ferestrele de attention si formatele cache pot modifica necesarul efectiv.

FlashAttention reduce traficul intre nivelurile de memorie GPU pentru calculul exact al attention-ului (sub rezerva diferentelor de rotunjire numerica). PagedAttention organizeaza memoria KV cache in blocuri pentru a limita fragmentarea si risipa la servire. Sunt optimizari distincte. Speculative decoding foloseste propuneri de tokeni si verificare prin modelul tinta; algoritmul exact poate conserva distributia tinta. Castigul depinde de rata de acceptare si de costul verificarii. [S70, S71, S72].


