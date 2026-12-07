### 3.6. Infrastructura locala: greutati, memorie si servire

Un model open-weight are ponderi disponibile in conditiile licentei sale. Aceasta eticheta nu implica automat libertatea de redistribuire, accesul la datele de antrenare sau conformitatea cu definitia Open Source AI a OSI. Verifica licenta modelului, codului si materialelor separat. [S68].

Cuantizarea reduce precizia unor reprezentari numerice. Limita teoretica pentru ponderile unui model de 7 miliarde de parametri este 14 GB la 16 biti si 3.5 GB la 4 biti (unitati zecimale). In practica apar metadate, scale de cuantizare, buffere, activari si KV cache. In plus, nu toate tensorele sunt obligatoriu stocate la aceeasi precizie. Un fisier care incape in VRAM nu garanteaza ca modelul poate servi contextul si concurenta dorite.

GGUF este un format de stocare pentru tensori si metadate ale modelelor, nu o metoda de cuantizare. Un server de inferenta incarca modelul si gestioneaza cererile, memoria si planificarea executiei. Ollama si vLLM sunt exemple de instrumente cu obiective operationale diferite; compatibilitatea depinde de model, backend si hardware. CUDA este platforma de calcul paralel NVIDIA, nu o cerinta universala pentru inferenta locala. [S69, S70].

