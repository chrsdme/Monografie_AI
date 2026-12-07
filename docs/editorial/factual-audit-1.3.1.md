# Audit factual si editorial RO/EN - editia 1.3.1

Data: 7 decembrie 2026.
Baseline: `62e4051b6f3d3c987889a2ff134347005e3bf683`.
Artifact Pages: [run 47785509812](https://github.com/chrsdme/Monografie_AI/actions/runs/47785509812), artifact 16043759643. Auditul se refera la continutul publicat, nu la un preview. Raportul nu este o certificare a tuturor afirmatiilor si nu reprezinta un review independent realizat de un al doilea evaluator.

## Metoda si acoperire

- Inventar: 42 pagini de continut per limba (84 in total), 22 capitole, 5 pagini de anexe/bibliografie, 201 definitii, 112 intrari bibliografice, 8 diagrame per limba, 8 studii didactice sau de proiect.
- Comparatie automata a continutului HTML extras din artifact: 321125 caractere RO si 314147 EN; 365 sectiuni/titluri per limba si 28 blocuri preformatate per limba. Aceleasi multimi de citari Sxx, cu multiplicitate, in toate cele 42 de perechi. Numarul sectiunilor si blocurilor de cod coincide. Comparatia numerica semnaleaza diferente de notatie zecimala; nu a identificat o schimbare de valoare in exemplele comparate. Nu este o demonstrare a echivalentei semantice.
- Citire tehnica si verificari punctuale pe definitii, explicatii, exemple si afirmatii sensibile. Bibliografia S01-S112 a fost parcursa prin deschiderea surselor, cautare sau consultarea repository-urilor originale. Accesarea unei surse nu echivaleaza cu verificarea fiecarei afirmatii care o citeaza.
- Recalcularea exemplelor si verificarea comportamentului Pydantic 2.13.5 in Python local. Nu au fost reproduse toate experimentele externe si nici nu s-a executat fiecare exemplu didactic.
- Fara modificarea arhivelor PDF existente, a istoricului editorial sau a statutului de review din manifestul EN. Corectiile de manuscris sunt in fragmentele canonice RO si EN, masterul RO si ambele manifeste. Release-ul ramane responsabil de numerotare si regenerare.

## Constatari si corectii

| ID | Locatie | Severitate / constatare | Remediere / dovada |
|---|---|---|---|
| F01 | 6.8 | Medie: validatorul Pydantic implicit converteste unele valori care nu sunt intregi JSON. | Field(strict=True, ge=1, le=3) in ambele exemple; explicarea conversiei. [Strict mode](https://docs.pydantic.dev/latest/concepts/strict_mode/). Test local: 1,2,3 acceptate; 0,4 respinse; "2", true, 2.0 acceptate in modul lax si respinse pentru campul strict. |
| F02 | 8.7 | Medie: distinctia dintre evaluarea reference-free din articolul RAGAS si metricile implementate astazi nu era suficient de explicita. | Variantele Context Recall folosesc referinte; Faithfulness masoara sustinerea din context, nu adevarul sursei. [RAGAS EACL 2024](https://aclanthology.org/2024.eacl-demo.16/), [Context Recall](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_recall/). |
| F03 | 17.5; anexa C | Medie: intervalele Wilson si regula celor trei necesita ipoteze statistice; testele agentilor pot fi corelate. | Explicitarea independentei si probabilitatii constante; valorile raman corecte in modelul binomial. Wilson 90/100: 82.563%-94.477%; 900/1000: 87.985%-91.709%; limita binomiala unilaterala exacta pentru 0/200: 100*(1-0.05**(1/200))=1.4867%. |
| F04 | 21.6; S34 | Medie: doua versiuni oficiale ale comunicatului Raleigh difera. | [Investor Relations](https://investor.servicenow.com/news/news-details/2026/Raleigh-North-Carolina-reduces-IT-service-desk-costs-by-66-with-ServiceNow-AI-agents/default.aspx) include 66%; [Newsroom](https://newsroom.servicenow.com/press-releases/details/2026/Raleigh-North-Carolina-reduces-IT-service-desk-costs-by-66-with-ServiceNow-AI-agents/default.aspx) nu include procentul, desi URL-ul il contine. Ambele sunt datate 8 octombrie 2026. Nu este cunoscut motivul diferentei. Cifra ramane atribuita furnizorului, nu validata independent. |
| F05 | Partea V; 21 | Mica: 21.6 nu mai este ultima sectiune; introducerea nu reflecta E-H. | Descriere actualizata, cu distinctia intre simulari, cazuri publice si proiect educational raportat. |
| F06 | 21, F4 | Mica: formulare prea larga despre permisiunea YouTube. | [captions.download](https://developers.google.com/youtube/v3/docs/captions/download) necesita dreptul de editare a subtitrarilor videoclipului. Nu este un API general pentru transcrierile altor creatori. |
| F07 | colectii/resurse; S50 | Mica: pagina de resurse indica editia veche (361), glosarul editia a doua (409); titlul EN al S50 era malformat. | Link actual si 409 termeni, 21 scenarii, 5 trasee conform [README original](https://github.com/ovidiuboticiu/lexicon-ai); titlu bibliografic reparat. Licenta textului CC BY-NC 4.0 si absenta unei licente de reutilizare a codului sunt confirmate de README, nu o validare a fiecarei definitii. |
| F08 | paginile de intrare ale celor 5 parti | Mica, tehnica: ID-ul titlului listei de capitole diferit intre limbi. | ID de compatibilitate identic pentru titlul generat EN; verificarea post-build este necesara. |

Nu a fost identificata o eroare care sa invalideze arhitectura fundamentala a monografiei. Aceasta concluzie este limitata la verificarile efectuate.

## Verificari de fond si bibliografie

| Surse | Rezultat / limite |
|---|---|
| S01-S08 | Transformer, lost-in-the-middle, instructiuni/context, function calling, MCP si RAG: documentatie si lucrari fundamentale consultate. S02 verificata si prin ACL Anthology. |
| S09-S18 | Liste OWASP, agent/workflow, harness, conventii OpenTelemetry (Development), NIST, glosar HAI: verificarile sustin distinctiile principale. S09 si S16 sunt editii diferite, nu versiuni contradictorii. |
| S19-S29 | Ghiduri aplicative, UNESCO, GraphRAG, RAGAS, computer use si LangGraph: surse consultate; precizarea F02. Ghidurile comerciale nu sunt benchmarks independent validate. |
| S30-S40 | Cordoba, Raleigh, AI Act, evaluari, A2A, tokenizare, caching si AAIF: verificari punctuale. S30 pastreaza cifrele raportate si discrepantele 66/26 conturi; S34 tratat prin F04. S31/S32: calendarul si amanarile sunt sustinute de Comisia Europeana; nu reprezinta consultanta juridica. S39: multiplicatorii depind de model si versiune. |
| S41-S44 | RFC 9315 si materialele despre Intent Engineering. S42 confirmata prin README original al repository-ului; termenul ramane emergent, nu standard. |
| S45-S50 | EGM: repository si ghiduri sustin metoda; pagina integrala S45 nu a fost accesibila direct in acest audit, iar cifra privind adoptarea interna nu este confirmata independent. S49: metadate video si articolul aceluiasi autor sustin subiectul, nu s-a revazut integral prezentarea. S50 confirmata prin README. |
| S51-S59 | RRF, autorizare pe obiecte, idempotenta, webhook-uri, Pydantic, NIST GenAI, MCP 2026-07-28, RLS si motive de oprire: verificari pe documentatie. F01 corecteaza exemplul Pydantic. |
| S60-S73 | Curs educational, gradienti, BPE, LLM, sampling, LoRA, QLoRA, MoE, Open Source AI, GGUF, PagedAttention, FlashAttention, speculative decoding si LLM-as-judge: surse consultate, distinctii de baza sustinute. |
| S74-S83 | Lectii Hysen Labs: securitate, retrieval, unelte, agent loop, planificare, proiecte si evaluare. Exemplele sunt raportate de autor; 36/36 acord in S81 nu demonstreaza detectie universala a erorilor (numai doua raspunsuri gresite). |
| S84-S92 | HTTP, retry, reranking, vector search, conversatii, observabilitate, caching si proiecte: documentatie si lectii consultate; cifrele externe nu au fost reproduse. |
| S93-S99 | Documentatie PyTorch, RoPE, SFT/RLHF/DPO, TRL, AGENTS.md: verificari punctuale; CrossEntropyLoss accepta logits, iar formele tintelor depind de modul de folosire. |
| S100-S112 | Licente, distilare, difuzie, ONNX, ASR/TTS, pgvector si materiale lexicon: distinctii verificate pe surse primare/documentatie si surse educationale. Nu reprezinta audit juridic sau reproductie experimentala. |

Confirmari suplimentare: LoRA 2*4096*8=65536, 0.390625% dintr-o matrice 4096*4096; ponderi brute 7B la 16/4 biti = 14/3.5 GB zecimali; WER 6/100=6%; MRR si hit rate sunt distincte; 12*20*48=11520; limitele contextului si KV cache nu sunt echivalente cu memoria totala de servire.

## Registru al paginilor (42 perechi)

Toate rutele de mai jos au trecut verificarea automata a numarului sectiunilor, citarii si blocurilor preformatate. Marcajul F arata corectiile punctuale din acest PR. Fara marcaj nu inseamna certificare semantica, ci ca nu a rezultat o corectie confirmata din verificarile efectuate.

| Ruta | Observatii |
|---|---|
| / | Paritate structurala |
| /introducere/ | Paritate structurala |
| /partea-1/ | F08 |
| /partea-1/01-ce-este-ai/ | Definitii si distinctii de baza |
| /partea-1/02-cum-functioneaza-llm/ | Mecanisme si formule |
| /partea-1/03-browser-cli-api-local/ | Infrastructura, memorie, licente |
| /partea-1/04-context/ | Context si cache |
| /partea-1/05-ce-putem-face-cu-ai/ | Capabilitati si WER |
| /partea-2/ | F08 |
| /partea-2/06-prompturi-instructiuni-briefuri/ | F01 |
| /partea-2/07-instrumente-api-conectori-mcp/ | Documentatie MCP si API |
| /partea-2/08-rag-memorie-cunostinte/ | F02 |
| /partea-2/09-automatizare-workflow-agent/ | Distinctii si limite |
| /partea-3/ | F08 |
| /partea-3/10-harness/ | Harness si executie |
| /partea-3/11-arhitectura-workflow-ai/ | Arhitectura |
| /partea-3/12-anatomia-agentului/ | Bucla agentului |
| /partea-3/13-specializare-clase-instante/ | Roluri si instante |
| /partea-3/14-orchestrare/ | Orchestrare si A2A |
| /partea-3/15-ai-engineering/ | Intent, context, harness |
| /partea-4/ | F08 |
| /partea-4/16-observabilitate/ | Traces, spans, metrici |
| /partea-4/17-evaluare-trust-score/ | F03 |
| /partea-4/18-securitate-guardrails/ | OWASP, autorizare, AI Act |
| /partea-4/19-fiabilitate-recuperare/ | Retry, idempotenta, checkpoint |
| /partea-4/20-cost-viteza-calitate/ | Calcule si interpretare |
| /partea-5/ | F05, F08 |
| /partea-5/21-studii-de-caz/ | F04, F05, F06 |
| /partea-5/22-cum-incepi/ | Recomandari didactice |
| /anexe/glosar/ | Inventar si verificari punctuale de terminologie |
| /anexe/sabloane/ | Sabloane, paritate |
| /anexe/evaluare/ | F03 |
| /anexe/metoda-surse/ | Metoda, istoric |
| /anexe/bibliografie/ | F01, F02, F04, F07; 112 surse |
| /articole/elephant-goldfish-model/ | Surse S45-S49; limite mentionate mai sus |
| /colectii/ | Paritate |
| /colectii/resurse/ | F07 |
| /colectii/orchestrare-multi-agent/ | Ghid aplicativ, exemple de configuratie |
| /colectii/experimente/ | Inventar de resurse |
| /colectii/fb-ai-romania/ | Inventar comunitate |
| /contribuie/ | Informatii proiect |
| /despre/ | Informatii proiect |

## Ce ramane neconfirmat

Un audit exhaustiv la nivel de afirmatie necesita un registru individual al afirmatiilor si dovada exacta pentru fiecare; nu a fost realizat in aceasta runda. Verificarile automate nu certifica traducerea. O revizuire semantica independenta a tuturor celor 278 fragmente, verificarea fiecarui exemplu executabil, recitirea integrala a tuturor documentelor externe si reproducerea experimentelor raportate raman neefectuate. Auditul Hysen Labs anterior cuprindea si pagini ale cursului/lexiconului care nu au devenit surse citate; aceasta runda nu declara rezolvata intreaga acea lista. S45 si S49 au limitele de acces descrise. Nu schimbam statutul "draft" al traducerii in manifest in lipsa dovezii de review independent. Pentru data sensibila si specificatii aflate in evolutie, consultarea surselor originale ramane necesara.

## Acceptare tehnica

Corectiile se verifica prin CI existent: reconstructie Studio, hash-uri, validare bilingva, build Wiki/PDF si verificare linkuri. Arhivele 1.3.1 raman imutabile. PR-ul propune numai corectiile sustinute de dovezile de mai sus si acest raport; nu afirma ca fiecare propozitie a fost validata independent.
