# Hysen Labs - runda editoriala 2

Data: 7 decembrie 2026. Baza: commitul de reconciliere Studio a2ec5079e5e3e4c4b64aa391f2e71ae5c41c03e0, PR #43. Ramura nu trebuie integrata inainte de reconciliere si verificarea publicarii. Nu se declara editia 1.3.0 completa.

## Evidenta pe lectii

Toate cele 27 lectii au fost deschise, cu extrase din corpul paginii consultate. Aceasta este o lectura partiala orientata spre identificarea de diferente editoriale, nu o reproducere a codului, o lectura integrala sau validare independenta a experimentelor.

| Lectie | Decizie si destinatie |
|---|---|
| [03-llm-apps/01-conversation](https://hysenlabs.com/course/03-llm-apps/01-conversation) | Istoric si sumarizare; completare 4.5. Nu confundam lipsa starii implicite cu imposibilitatea aplicatiilor de a mentine stare. |
| [03-llm-apps/02-streaming](https://hysenlabs.com/course/03-llm-apps/02-streaming) | Fragmente si SSE; acoperit in 3.7, 18.5 si 19.7; diferenta TTFT/durata totala. |
| [03-llm-apps/03-tool-calling](https://hysenlabs.com/course/03-llm-apps/03-tool-calling) | Selectie, apeluri paralele si erori; acoperit 7.1–7.7; campurile de reasoning sunt dependente de API. |
| [03-llm-apps/04-errors-and-cost](https://hysenlabs.com/course/03-llm-apps/04-errors-and-cost) | Retry, backoff, concurenta si cost; 19.7 si RFC 9110/6585; buget cumulativ. |
| [03-llm-apps/05-project-repobot-v1](https://hysenlabs.com/course/03-llm-apps/05-project-repobot-v1) | Exemplu Q&A fara retrieval; 21.11; fara generalizarea scorului din sase intrebari. |
| [04-rag/01-why-rag](https://hysenlabs.com/course/04-rag/01-why-rag) | Diferenta intre material extern si cunostinte parametrice; acoperit 8.1–8.3; nu presupunem ca RAG este intotdeauna solutia. |
| [04-rag/02-chunking](https://hysenlabs.com/course/04-rag/02-chunking) | Segmentare fixa/structurala, blocuri de cod; acoperit 8.14; limita soft versus hard. |
| [04-rag/03-vector-search](https://hysenlabs.com/course/04-rag/03-vector-search) | Embeddinguri multilingve, hit rate si MRR; 8.12 si 8.14. |
| [04-rag/04-hybrid-rerank](https://hysenlabs.com/course/04-rag/04-hybrid-rerank) | BM25, RRF, reformulare, cross-encoder; 8.11–8.14; efectul se masoara, nu se presupune. |
| [04-rag/05-citations](https://hysenlabs.com/course/04-rag/05-citations) | Identificator de citare versus sustinere semantica; acoperit 8.14. |
| [04-rag/06-rag-eval](https://hysenlabs.com/course/04-rag/06-rag-eval) | Separarea recuperarii si generarii, judecator fallibil; 8.12 si 17.12. |
| [04-rag/07-project-repobot-v2](https://hysenlabs.com/course/04-rag/07-project-repobot-v2) | Reformularea intrebarilor de continuare, index persistent; 8.14 si 21.11. |
| [05-agents/01-agent-or-workflow](https://hysenlabs.com/course/05-agents/01-agent-or-workflow) | Workflow fix versus decizie agentica; deja cap. 9 si 14. Experimentul nu include toate costurile de reformulare. |
| [05-agents/02-agent-loop](https://hysenlabs.com/course/05-agents/02-agent-loop) | Model simulat, limite si rezultate de unelte; 10.4. |
| [05-agents/03-tool-design](https://hysenlabs.com/course/05-agents/03-tool-design) | Schema, descriere, raspuns minimal si eroare controlata; 7.5. |
| [05-agents/04-planning-reflection](https://hysenlabs.com/course/05-agents/04-planning-reflection) | Planificare/revizuire pot introduce regresii; 12.5. |
| [05-agents/05-memory](https://hysenlabs.com/course/05-agents/05-memory) | Memorie persistenta, actualizare, stergere si date sensibile; deja cap. 8 si 18.9; timpul mai nou nu face automat informatia mai autoritativa. |
| [05-agents/06-multi-agent](https://hysenlabs.com/course/05-agents/06-multi-agent) | Worker/supervisor si compromisuri de context; deja 14.7–14.12; exemplul nu demonstreaza economie universala. |
| [05-agents/07-mcp](https://hysenlabs.com/course/05-agents/07-mcp) | Server/client si tool discovery; 7.4/7.7; S57 pentru protocol; configurarea variaza intre produse. |
| [05-agents/08-agent-security](https://hysenlabs.com/course/05-agents/08-agent-security) | Aprobari si continut necreditat; 18.9; experimente simulate, fara garantiile de productie. |
| [05-agents/09-project-repobot-v3](https://hysenlabs.com/course/05-agents/09-project-repobot-v3) | Citirea sursei si concurenta bibliotecilor locale; 14.7 si 21.11. |
| [06-production/01-eval-set](https://hysenlabs.com/course/06-production/01-eval-set) | Set pe categorii si cazuri de regresie; deja 17.11; nu presupunem ca 36 cazuri sunt suficiente. |
| [06-production/02-llm-judge](https://hysenlabs.com/course/06-production/02-llm-judge) | Acord 36/36 cu autorul, doua raspunsuri gresite; 17.12, fara generalizare. |
| [06-production/03-observability](https://hysenlabs.com/course/06-production/03-observability) | Trace/span, corelare, date sensibile; 16.4 si OpenTelemetry. |
| [06-production/04-cost-latency](https://hysenlabs.com/course/06-production/04-cost-latency) | Cache prefix versus rezultat, rutare si concurenta; 20.5/20.7; preturile si procentele nu se preiau drept universale. |
| [06-production/05-guardrails](https://hysenlabs.com/course/06-production/05-guardrails) | Clasificare si redactie streaming; 18.5; filtrele per fragment/linie nu sunt garantii de confidentialitate. |
| [06-production/06-project-repobot-v4](https://hysenlabs.com/course/06-production/06-project-repobot-v4) | Demo web, input/output filters, trace si limite; 18.5/21.11; Docker declarat netestat. |

## Verificari externe

- RFC 9110, RFC 6585: semantica HTTP, idempotenta si 429/Retry-After (S84–S85).
- Sentence Transformers: bi-encoder vs cross-encoder (S86). Performanta depinde de model si date; nu presupunem ca reranking-ul creste intotdeauna scorul.
- OpenTelemetry: trace si span (S90); conventiile GenAI din S12 sunt documentatie separata.
- MCP 2026-07-28 (S57), Anthropic Building effective agents (S10), OWASP LLM Top 10 (S09/S16): consultate pentru distinctia protocol, harness, autorizare si riscuri; exemplele de produs nu sunt standarde universale.
- Documentatia SDK OpenAI Python: https://github.com/openai/openai-python#retries . Retry-urile implicite se verifica pe versiunea instalata; exemplul numeric din 19.7 este ilustrativ.

## Integrare si verificare

12 extensii in sectiunile existente, un nou studiu de caz (21.11), 8 termeni, 18 referinte noi (S75–S92). Cele 270 de fragmente de baza au fost verificate fata de arborele Git (dimensiune si hash blob) si SHA-256 din manifest. Modificarile sunt aplicate in fragmente si manuscrisul se reasambleaza din acestea. Total 271 fragmente; hash final `10e52af1bbcbea0ba802dcb6c7bd54fce04a2dee80041b3ae4ae6ee6673029ff`. ID-urile existente si arhivele sunt pastrate. Build-ul Python, PDF, Wiki si testele CI nu au fost executate local. Nicio publicare si nicio schimbare de versiune nu sunt facute de aceasta ramura. Rebase/reconciliere obligatorie daca main sau PR-ul de arhivare avanseaza.
