### 2.7. De la tokenizare la Transformer

Un tokenizer cu Byte Pair Encoding (BPE) construieste unitati prin imbinarea iterativa a perechilor frecvente. Varianta byte-level porneste de la octeti; BPE nu este obligatoriu byte-level si nici singura metoda de tokenizare. Vocabularul si regulile de segmentare difera intre modele. [S62].

In Transformer, attention combina reprezentarile in functie de compatibilitatea dintre interogari (Q) si chei (K), folosind valorile (V). Forma clasica este softmax(QK^T / sqrt(d_k)) V. Multi-head attention permite mai multe proiectii in paralel; informatia de pozitie face diferenta dintre ordini de tokeni. Intr-un decoder autoregresiv, masca cauzala impiedica accesul la tokenii viitori in antrenarea predictiei urmatorului token. Nu toate modelele Transformer sunt decodere autoregresive. [S01].

In timpul pretraining-ului, modelul poate primi ca tinta tokenul urmator dintr-o secventa de antrenare. Cross-entropy penalizeaza probabilitatea scazuta atribuita tintei. Pentru modele autoregresive, perplexity este exponentiala pierderii medii logaritmice pe token, cu logaritm natural. Este utila la comparatii controlate, dar valori obtinute cu tokenizatoare sau distributii de date diferite nu sunt direct comparabile. Perplexitatea mica nu implica factualitate, securitate sau utilitate agentica. [S60, S63].

Blocurile unui Transformer decoder combina frecvent attention cauzala, transformari feed-forward, conexiuni reziduale si normalizare. Feed-forward transforma reprezentarea fiecarui token, iar attention permite schimbul de informatie intre pozitii. Conexiunea reziduala x + f(x) ofera o cale directa gradientului, fara a garanta stabilitatea antrenarii. LayerNorm normalizeaza dimensiunile selectate ale reprezentarii si poate aplica parametri invatabili; iesirea finala nu are obligatoriu media exact zero si varianta unu. [S01, S94].

RoPE (Rotary Position Embedding) introduce pozitia prin rotatii ale componentelor query si key. Produsul scalar al vectorilor rotiti incorporeaza informatia de pozitie relativa. Aceasta metoda nu garanteaza extrapolarea la lungimi nelimitate. [S95].

