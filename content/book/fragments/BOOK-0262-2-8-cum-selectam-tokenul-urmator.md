### 2.8. Cum selectam tokenul urmator

Modelul produce scoruri numite logits. Softmax le transforma intr-o distributie de probabilitate. Pentru temperatura T > 0, putem aplica softmax(logits / T). O temperatura mica accentueaza diferentele dintre scoruri, una mare le reduce. Greedy decoding selecteaza candidatul cu probabilitate maxima; top-k limiteaza candidatii la k, iar top-p pastreaza cel mai mic prefix de candidati ordonati descrescator dupa probabilitate, cu masa cumulata de cel putin p (inainte de renormalizare). Parametrii exacti si ordinea filtrelor depind de motorul de inferenta.

Exemplu propriu: pentru candidati A, B, C cu probabilitati 0.6, 0.3, 0.1, top-k=2 elimina C. Dupa renormalizare, A are probabilitatea 2/3 si B 1/3. Cu top-p=0.8, primii doi candidati sunt suficienti. Temperatura zero nu garanteaza reproducibilitate bit-cu-bit pe toate platformele: implementarea, hardware-ul si versiunea serviciului conteaza. [S64].

