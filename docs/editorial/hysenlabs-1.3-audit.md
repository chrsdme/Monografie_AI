# Audit editorial Hysen Labs si migratie EN/RO - lucru in curs

Data: 2026-12-07. Baza initiala: editia 1.2.10. Baza curenta: editia 1.2.11, arhivata. Propunere de editie: 1.3.0 (neaplicata). Audit in lucru; acest document nu atesta finalizarea sau publicarea editiei bilingve.

## Stadiu demonstrabil (runda initiala, istoric)

- 75 URL-uri de curs (12 module si 63 lectii) si 89 intrari de lexicon, dintre care 82 unice. Total 164 intrari furnizate, 157 unice dupa deduplicare.
- 11 pagini de prezentare cu text disponibil; modulul 09 fara continut accesibil prin browser. 4 lectii cu extrase substantiale consultate, 24 lectii deschise cu structura disponibila; 4 pagini de lexicon deschise cu text introductiv, agent-harness inaccesibil. Restul sunt inventariate, NU verificate.
- Manuscrisul RO din aceasta ramura include 11 subsectiuni noi (2.6–2.9, 3.6–3.7, 4.7, 8.14, 17.12, 18.9, 20.7), 18 definitii si S60–S74. Prima integrare, nu audit editorial complet. Nu s-a rulat generatorul, nici testele.
- Nu s-au reprodus experimentele Hysen Labs. Nu se copieaza cursul si nu se aplica licenta MIT a monografiei materialelor tertilor. Exemplele noi sunt proprii, marcate ilustrativ.
- Verificari primare: Transformer (S01 existent), BPE (S62), PyTorch/autograd (S61), LoRA (S65), QLoRA (S66), MoE (S67), OSI (S68), GGUF (S69), PagedAttention (S70), FlashAttention (S71), speculative decoding (S72), evaluator LLM (S73). Inainte de release, verificati acoperirea afirmatiilor individuale si ancorele.
- Traducerea de lucru EN a celor 11 subsectiuni si 18 definitii noi este in `hysenlabs-1.3-en-additions.md`. Verificarea prin recitire GitHub a confirmat fiecare identificator de subsectiune o singura data in RO si EN, 74 identificatori bibliografici unici in RO si blob-ul main neschimbat. Aceasta verificare nu inlocuieste testele de build, paritatea semantica si revizuirea editoriala.
- Lipsesc inca lectura individuala integrala, reconcilierea fragmentelor Studio, traducerea integrala, Wiki EN, switcher, PDF EN, build-urile si publicarea. Main neschimbat.

## Corectii de principiu pentru etapa editoriala

| Subiect | Tratament |
|---|---|
| Model cu ponderi publice | Distinct de Open Source AI; licenta trebuie citita. |
| Temperature 0 | Nu promite determinism complet la nivel de sistem. |
| BPE | Nu presupune ca toate variantele pornesc de la octeti. |
| KV cache | Nu este memorie persistenta ori mecanism universal de facturare. |
| FlashAttention | Exact in sens algoritmic, nu garanteaza egalitate bit-cu-bit. |
| Speculative decoding | Varianta exacta conserva distributia, nu cere identitate a fiecarei secvente generate independent. |
| LLM-as-judge | Rezultatele experimentale necesita calibrare si date rezervate. |
| RAG | Existenta unei citari nu inseamna ca sursa sustine afirmatia. |
| Agent security | Rezultatul pe un experiment cu operator simulat nu garanteaza securitatea in productie. |
| Licente / SQL | Integrare numai cand subiectul sprijina scopul monografiei; savepoint nu inverseaza efecte externe. |

## Inventar curs

| URL | Evidenta curenta | Capitol propus |
|---|---|---|
| [00-start](https://hysenlabs.com/course/00-start) | Prezentare consultata | 1–4 |
| [00-start/01-how-to-learn](https://hysenlabs.com/course/00-start/01-how-to-learn) | Pagina deschisa, structura vizibila | 1–4 |
| [00-start/02-setup](https://hysenlabs.com/course/00-start/02-setup) | Pagina deschisa, structura vizibila | 1–4 |
| [00-start/03-first-call](https://hysenlabs.com/course/00-start/03-first-call) | Pagina deschisa, structura vizibila | 1–4 |
| [01-llm-basics](https://hysenlabs.com/course/01-llm-basics) | Prezentare consultata | 2–4,20 |
| [01-llm-basics/01-tokens](https://hysenlabs.com/course/01-llm-basics/01-tokens) | Pagina deschisa, structura vizibila | 2–4,20 |
| [01-llm-basics/02-next-token](https://hysenlabs.com/course/01-llm-basics/02-next-token) | Pagina deschisa, structura vizibila | 2–4,20 |
| [01-llm-basics/03-sampling](https://hysenlabs.com/course/01-llm-basics/03-sampling) | Extras consultat | 2–4,20 |
| [01-llm-basics/04-context-and-cost](https://hysenlabs.com/course/01-llm-basics/04-context-and-cost) | Pagina deschisa, structura vizibila | 2–4,20 |
| [01-llm-basics/05-embeddings](https://hysenlabs.com/course/01-llm-basics/05-embeddings) | Pagina deschisa, structura vizibila | 2–4,20 |
| [01-llm-basics/06-choosing-models](https://hysenlabs.com/course/01-llm-basics/06-choosing-models) | Pagina deschisa, structura vizibila | 2–4,20 |
| [02-prompting](https://hysenlabs.com/course/02-prompting) | Prezentare consultata | 6,15,17 |
| [02-prompting/01-prompt-structure](https://hysenlabs.com/course/02-prompting/01-prompt-structure) | Pagina deschisa, structura vizibila | 6,15,17 |
| [02-prompting/02-few-shot](https://hysenlabs.com/course/02-prompting/02-few-shot) | Pagina deschisa, structura vizibila | 6,15,17 |
| [02-prompting/03-reasoning](https://hysenlabs.com/course/02-prompting/03-reasoning) | Pagina deschisa, structura vizibila | 6,15,17 |
| [02-prompting/04-json-output](https://hysenlabs.com/course/02-prompting/04-json-output) | Pagina deschisa, structura vizibila | 6,15,17 |
| [02-prompting/05-prompt-testing](https://hysenlabs.com/course/02-prompting/05-prompt-testing) | Pagina deschisa, structura vizibila | 6,15,17 |
| [03-llm-apps](https://hysenlabs.com/course/03-llm-apps) | Prezentare consultata | 3,4,7,19,21 |
| [03-llm-apps/01-conversation](https://hysenlabs.com/course/03-llm-apps/01-conversation) | Extrase consultate, runda 2; vezi raportul dedicat | 3,4,7,19,21 |
| [03-llm-apps/02-streaming](https://hysenlabs.com/course/03-llm-apps/02-streaming) | Extrase consultate, runda 2; vezi raportul dedicat | 3,4,7,19,21 |
| [03-llm-apps/03-tool-calling](https://hysenlabs.com/course/03-llm-apps/03-tool-calling) | Extrase consultate, runda 2; vezi raportul dedicat | 3,4,7,19,21 |
| [03-llm-apps/04-errors-and-cost](https://hysenlabs.com/course/03-llm-apps/04-errors-and-cost) | Extrase consultate, runda 2; vezi raportul dedicat | 3,4,7,19,21 |
| [03-llm-apps/05-project-repobot-v1](https://hysenlabs.com/course/03-llm-apps/05-project-repobot-v1) | Extrase consultate, runda 2; vezi raportul dedicat | 3,4,7,19,21 |
| [04-rag](https://hysenlabs.com/course/04-rag) | Prezentare consultata | 8,17,21 |
| [04-rag/01-why-rag](https://hysenlabs.com/course/04-rag/01-why-rag) | Extrase consultate, runda 2; vezi raportul dedicat | 8,17,21 |
| [04-rag/02-chunking](https://hysenlabs.com/course/04-rag/02-chunking) | Extrase consultate, runda 2; vezi raportul dedicat | 8,17,21 |
| [04-rag/03-vector-search](https://hysenlabs.com/course/04-rag/03-vector-search) | Extrase consultate, runda 2; vezi raportul dedicat | 8,17,21 |
| [04-rag/04-hybrid-rerank](https://hysenlabs.com/course/04-rag/04-hybrid-rerank) | Extrase consultate, runda 2; vezi raportul dedicat | 8,17,21 |
| [04-rag/05-citations](https://hysenlabs.com/course/04-rag/05-citations) | Extrase consultate, runda 2; vezi raportul dedicat | 8,17,21 |
| [04-rag/06-rag-eval](https://hysenlabs.com/course/04-rag/06-rag-eval) | Extrase consultate, runda 2; vezi raportul dedicat | 8,17,21 |
| [04-rag/07-project-repobot-v2](https://hysenlabs.com/course/04-rag/07-project-repobot-v2) | Extrase consultate, runda 2; vezi raportul dedicat | 8,17,21 |
| [05-agents](https://hysenlabs.com/course/05-agents) | Prezentare consultata | 7,9–14,18,21 |
| [05-agents/01-agent-or-workflow](https://hysenlabs.com/course/05-agents/01-agent-or-workflow) | Extrase consultate, runda 2; vezi raportul dedicat | 7,9–14,18,21 |
| [05-agents/02-agent-loop](https://hysenlabs.com/course/05-agents/02-agent-loop) | Extrase consultate, runda 2; vezi raportul dedicat | 7,9–14,18,21 |
| [05-agents/03-tool-design](https://hysenlabs.com/course/05-agents/03-tool-design) | Extrase consultate, runda 2; vezi raportul dedicat | 7,9–14,18,21 |
| [05-agents/04-planning-reflection](https://hysenlabs.com/course/05-agents/04-planning-reflection) | Extrase consultate, runda 2; vezi raportul dedicat | 7,9–14,18,21 |
| [05-agents/05-memory](https://hysenlabs.com/course/05-agents/05-memory) | Extrase consultate, runda 2; vezi raportul dedicat | 7,9–14,18,21 |
| [05-agents/06-multi-agent](https://hysenlabs.com/course/05-agents/06-multi-agent) | Extrase consultate, runda 2; vezi raportul dedicat | 7,9–14,18,21 |
| [05-agents/07-mcp](https://hysenlabs.com/course/05-agents/07-mcp) | Extrase consultate, runda 2; vezi raportul dedicat | 7,9–14,18,21 |
| [05-agents/08-agent-security](https://hysenlabs.com/course/05-agents/08-agent-security) | Extrase consultate, runda 2; vezi raportul dedicat | 7,9–14,18,21 |
| [05-agents/09-project-repobot-v3](https://hysenlabs.com/course/05-agents/09-project-repobot-v3) | Extrase consultate, runda 2; vezi raportul dedicat | 7,9–14,18,21 |
| [06-production](https://hysenlabs.com/course/06-production) | Prezentare consultata | 16–21 |
| [06-production/01-eval-set](https://hysenlabs.com/course/06-production/01-eval-set) | Extrase consultate, runda 2; vezi raportul dedicat | 16–21 |
| [06-production/02-llm-judge](https://hysenlabs.com/course/06-production/02-llm-judge) | Extrase consultate, runda 2; vezi raportul dedicat | 16–21 |
| [06-production/03-observability](https://hysenlabs.com/course/06-production/03-observability) | Extrase consultate, runda 2; vezi raportul dedicat | 16–21 |
| [06-production/04-cost-latency](https://hysenlabs.com/course/06-production/04-cost-latency) | Extrase consultate, runda 2; vezi raportul dedicat | 16–21 |
| [06-production/05-guardrails](https://hysenlabs.com/course/06-production/05-guardrails) | Extrase consultate, runda 2; vezi raportul dedicat | 16–21 |
| [06-production/06-project-repobot-v4](https://hysenlabs.com/course/06-production/06-project-repobot-v4) | Extrase consultate, runda 2; vezi raportul dedicat | 16–21 |
| [07-ai-coding](https://hysenlabs.com/course/07-ai-coding) | Prezentare consultata | 3,15,21,22 |
| [07-ai-coding/01-tool-forms](https://hysenlabs.com/course/07-ai-coding/01-tool-forms) | Extrase din corp consultate, runda 3; vezi raportul dedicat | 3,15,21,22 |
| [07-ai-coding/02-context-rules](https://hysenlabs.com/course/07-ai-coding/02-context-rules) | Extrase din corp consultate, runda 3; vezi raportul dedicat | 3,15,21,22 |
| [07-ai-coding/03-workflow](https://hysenlabs.com/course/07-ai-coding/03-workflow) | Extrase din corp consultate, runda 3; vezi raportul dedicat | 3,15,21,22 |
| [08-neural-nets](https://hysenlabs.com/course/08-neural-nets) | Prezentare consultata | 1,2 |
| [08-neural-nets/01-linear-regression](https://hysenlabs.com/course/08-neural-nets/01-linear-regression) | Extrase din corp consultate, runda 3; vezi raportul dedicat | 1,2 |
| [08-neural-nets/02-gradient-descent](https://hysenlabs.com/course/08-neural-nets/02-gradient-descent) | Extrase din corp consultate, runda 3; vezi raportul dedicat | 1,2 |
| [08-neural-nets/03-backprop](https://hysenlabs.com/course/08-neural-nets/03-backprop) | Extras consultat | 1,2 |
| [08-neural-nets/04-pytorch](https://hysenlabs.com/course/08-neural-nets/04-pytorch) | Extrase din corp consultate, runda 3; vezi raportul dedicat | 1,2 |
| [08-neural-nets/05-digits](https://hysenlabs.com/course/08-neural-nets/05-digits) | Extrase din corp consultate, runda 3; vezi raportul dedicat | 1,2 |
| [08-neural-nets/06-overfitting](https://hysenlabs.com/course/08-neural-nets/06-overfitting) | Extrase din corp consultate, runda 3; vezi raportul dedicat | 1,2 |
| [09-transformer](https://hysenlabs.com/course/09-transformer) | Blocaj: pagina fara text | 2,4 |
| [09-transformer/01-bpe](https://hysenlabs.com/course/09-transformer/01-bpe) | Extras consultat | 2,4 |
| [09-transformer/02-attention](https://hysenlabs.com/course/09-transformer/02-attention) | Pagina deschisa, structura vizibila | 2,4 |
| [09-transformer/03-heads-positions](https://hysenlabs.com/course/09-transformer/03-heads-positions) | Extrase din corp consultate, runda 3; vezi raportul dedicat | 2,4 |
| [09-transformer/04-gpt](https://hysenlabs.com/course/09-transformer/04-gpt) | Extrase din corp consultate, runda 3; vezi raportul dedicat | 2,4 |
| [09-transformer/05-training](https://hysenlabs.com/course/09-transformer/05-training) | Pagina deschisa, structura vizibila | 2,4 |
| [09-transformer/06-generation](https://hysenlabs.com/course/09-transformer/06-generation) | Pagina deschisa, structura vizibila | 2,4 |
| [09-transformer/07-from-gpt-to-llm](https://hysenlabs.com/course/09-transformer/07-from-gpt-to-llm) | Extrase din corp consultate, runda 3; vezi raportul dedicat | 2,4 |
| [10-finetune-deploy](https://hysenlabs.com/course/10-finetune-deploy) | Prezentare consultata | 2,3,20 |
| [10-finetune-deploy/01-when-to-finetune](https://hysenlabs.com/course/10-finetune-deploy/01-when-to-finetune) | Extrase din corp consultate, runda 3; vezi raportul dedicat | 2,3,20 |
| [10-finetune-deploy/02-lora](https://hysenlabs.com/course/10-finetune-deploy/02-lora) | Pagina deschisa, structura vizibila | 2,3,20 |
| [10-finetune-deploy/03-lora-qwen](https://hysenlabs.com/course/10-finetune-deploy/03-lora-qwen) | Extrase din corp consultate, runda 3; vezi raportul dedicat | 2,3,20 |
| [10-finetune-deploy/04-ollama-quantization](https://hysenlabs.com/course/10-finetune-deploy/04-ollama-quantization) | Pagina deschisa, structura vizibila | 2,3,20 |
| [10-finetune-deploy/05-vllm](https://hysenlabs.com/course/10-finetune-deploy/05-vllm) | Pagina deschisa, structura vizibila | 2,3,20 |
| [11-capstone](https://hysenlabs.com/course/11-capstone) | Prezentare consultata | 21,22 |
| [11-capstone/01-project](https://hysenlabs.com/course/11-capstone/01-project) | Extrase din corp consultate, runda 3; vezi raportul dedicat | 21,22 |

## Inventar lexicon

| URL | Evidenta curenta | Capitol propus |
|---|---|---|
| [embeddings](https://hysenlabs.com/learn/embeddings) | Extras disponibil; runda 4 | 8 |
| [local-llm](https://hysenlabs.com/learn/local-llm) | Extras disponibil; runda 4 | 3,4,20 |
| [tokenizer](https://hysenlabs.com/learn/tokenizer) | Extras disponibil; runda 4 | 2 |
| [fine-tuning](https://hysenlabs.com/learn/fine-tuning) | Extras disponibil; runda 4 | 2 |
| [function-calling](https://hysenlabs.com/learn/function-calling) | Extras disponibil; runda 4 | 6,7 |
| [prompt-engineering](https://hysenlabs.com/learn/prompt-engineering) | Extras disponibil; runda 4 | 6,7 |
| [permissive-license](https://hysenlabs.com/learn/permissive-license) | Extras disponibil; runda 4 | 3,22 / anexa licente |
| [a2a-protocol](https://hysenlabs.com/learn/a2a-protocol) | Inaccesibil prin browser; verificare individuala nefinalizata | 9–15 |
| [agent-harness](https://hysenlabs.com/learn/agent-harness) | Inaccesibil prin browser; verificare individuala nefinalizata | 9–15 |
| [attention](https://hysenlabs.com/learn/attention) | Inaccesibil prin browser; verificare individuala nefinalizata | 2 |
| [benchmark](https://hysenlabs.com/learn/benchmark) | Inaccesibil prin browser; verificare individuala nefinalizata | 17–19 |
| [checkpoint](https://hysenlabs.com/learn/checkpoint) | Inaccesibil prin browser; verificare individuala nefinalizata | 17–19 |
| [coding-agent](https://hysenlabs.com/learn/coding-agent) | Inaccesibil prin browser; verificare individuala nefinalizata | 9–15 |
| [computer-use-agent](https://hysenlabs.com/learn/computer-use-agent) | Inaccesibil prin browser; verificare individuala nefinalizata | 9–15 |
| [distributed-training](https://hysenlabs.com/learn/distributed-training) | Inaccesibil prin browser; verificare individuala nefinalizata | 2 |
| [frontier-model](https://hysenlabs.com/learn/frontier-model) | Inaccesibil prin browser; verificare individuala nefinalizata | 2 |
| [inference](https://hysenlabs.com/learn/inference) | Extras disponibil; runda 4 | 2 |
| [llm-as-a-judge](https://hysenlabs.com/learn/llm-as-a-judge) | Inaccesibil prin browser; verificare individuala nefinalizata | 17–19 |
| [model-context-protocol-mcp](https://hysenlabs.com/learn/model-context-protocol-mcp) | Inaccesibil prin browser; verificare individuala nefinalizata | 6,7 |
| [model-routing](https://hysenlabs.com/learn/model-routing) | Inaccesibil prin browser; verificare individuala nefinalizata | 3,4,20 |
| [on-device-model](https://hysenlabs.com/learn/on-device-model) | Inaccesibil prin browser; verificare individuala nefinalizata | 3,4,20 |
| [output-token-limit](https://hysenlabs.com/learn/output-token-limit) | Inaccesibil prin browser; verificare individuala nefinalizata | 3,4,20 |
| [perplexity](https://hysenlabs.com/learn/perplexity) | Inaccesibil prin browser; verificare individuala nefinalizata | 2 |
| [reasoning-level](https://hysenlabs.com/learn/reasoning-level) | Inaccesibil prin browser; verificare individuala nefinalizata | 2 |
| [red-teaming](https://hysenlabs.com/learn/red-teaming) | Inaccesibil prin browser; verificare individuala nefinalizata | 17–19 |
| [reinforcement-learning](https://hysenlabs.com/learn/reinforcement-learning) | Inaccesibil prin browser; verificare individuala nefinalizata | 2 |
| [sandbox](https://hysenlabs.com/learn/sandbox) | Inaccesibil prin browser; verificare individuala nefinalizata | 17–19 |
| [semantic-memory](https://hysenlabs.com/learn/semantic-memory) | Inaccesibil prin browser; verificare individuala nefinalizata | 8 |
| [subagent](https://hysenlabs.com/learn/subagent) | Inaccesibil prin browser; verificare individuala nefinalizata | 9–15 |
| [system-prompt](https://hysenlabs.com/learn/system-prompt) | Inaccesibil prin browser; verificare individuala nefinalizata | 6,7 |
| [token](https://hysenlabs.com/learn/token) | Inaccesibil prin browser; verificare individuala nefinalizata | 2 |
| [tool-calling](https://hysenlabs.com/learn/tool-calling) | Inaccesibil prin browser; verificare individuala nefinalizata | 6,7 |
| [top-k-sampling](https://hysenlabs.com/learn/top-k-sampling) | Inaccesibil prin browser; verificare individuala nefinalizata | 2 |
| [trajectory](https://hysenlabs.com/learn/trajectory) | Inaccesibil prin browser; verificare individuala nefinalizata | 9–15 |
| [vector-search](https://hysenlabs.com/learn/vector-search) | Inaccesibil prin browser; verificare individuala nefinalizata | 8 |
| [postgresql-transaction-savepoints](https://hysenlabs.com/learn/postgresql-transaction-savepoints) | Inaccesibil prin browser; verificare individuala nefinalizata | 17–19 |
| [copyleft](https://hysenlabs.com/learn/copyleft) | Extras disponibil; runda 4 | 3,22 / anexa licente |
| [diffusion-model](https://hysenlabs.com/learn/diffusion-model) | Extras disponibil; runda 4 | 2 |
| [multi-agent-system](https://hysenlabs.com/learn/multi-agent-system) | Pagina accesibila; extras insuficient, comparatie terminologica | 9–15 |
| [source-available-license](https://hysenlabs.com/learn/source-available-license) | Extras disponibil; runda 4 | 3,22 / anexa licente |
| [agpl](https://hysenlabs.com/learn/agpl) | Inaccesibil prin browser; verificare individuala nefinalizata | 3,22 / anexa licente |
| [ai-coding-agent](https://hysenlabs.com/learn/ai-coding-agent) | Pagina accesibila; extras insuficient, comparatie terminologica | 9–15 |
| [ai-agent](https://hysenlabs.com/learn/ai-agent) | Pagina accesibila; extras insuficient, comparatie terminologica | 9–15 |
| [api-gateway](https://hysenlabs.com/learn/api-gateway) | Pagina accesibila; extras insuficient, comparatie terminologica | 3,4,20 |
| [attention-mechanism](https://hysenlabs.com/learn/attention-mechanism) | Pagina accesibila; extras insuficient, comparatie terminologica | 2 |
| [open-weight-model](https://hysenlabs.com/learn/open-weight-model) | Extras introductiv consultat anterior | 3,4,20 |
| [chunking](https://hysenlabs.com/learn/chunking) | Extras disponibil; runda 4 | 8 |
| [computer-use](https://hysenlabs.com/learn/computer-use) | Pagina accesibila; extras insuficient, comparatie terminologica | 9–15 |
| [context-window](https://hysenlabs.com/learn/context-window) | Pagina accesibila; extras insuficient, comparatie terminologica | 3,4,20 |
| [cuda](https://hysenlabs.com/learn/cuda) | Pagina accesibila; extras insuficient, comparatie terminologica | 3,4,20 |
| [flash-attention](https://hysenlabs.com/learn/flash-attention) | Extras introductiv consultat anterior | 2 |
| [gguf](https://hysenlabs.com/learn/gguf) | Pagina accesibila; extras insuficient, comparatie terminologica | 3,4,20 |
| [graphrag](https://hysenlabs.com/learn/graphrag) | Pagina accesibila; extras insuficient, comparatie terminologica | 8 |
| [hallucination](https://hysenlabs.com/learn/hallucination) | Pagina accesibila; extras insuficient, comparatie terminologica | 17–19 |
| [hybrid-search](https://hysenlabs.com/learn/hybrid-search) | Pagina accesibila; extras insuficient, comparatie terminologica | 8 |
| [knowledge-distillation](https://hysenlabs.com/learn/knowledge-distillation) | Extras disponibil; runda 4 | 2 |
| [kv-cache](https://hysenlabs.com/learn/kv-cache) | Extras introductiv consultat anterior | 3,4,20 |
| [llm-evaluation](https://hysenlabs.com/learn/llm-evaluation) | Pagina accesibila; extras insuficient, comparatie terminologica | 17–19 |
| [llm-gateway](https://hysenlabs.com/learn/llm-gateway) | Extras disponibil; runda 4 | 3,4,20 |
| [guardrails](https://hysenlabs.com/learn/guardrails) | Inaccesibil prin browser; verificare individuala nefinalizata | 17–19 |
| [inference-server](https://hysenlabs.com/learn/inference-server) | Pagina accesibila; extras insuficient, comparatie terminologica | 3,4,20 |
| [lora](https://hysenlabs.com/learn/lora) | Pagina accesibila; extras insuficient, comparatie terminologica | 2 |
| [mixture-of-experts](https://hysenlabs.com/learn/mixture-of-experts) | Pagina accesibila; extras insuficient, comparatie terminologica | 2 |
| [mcp](https://hysenlabs.com/learn/mcp) | Pagina accesibila; extras insuficient, comparatie terminologica | 6,7 |
| [quantization](https://hysenlabs.com/learn/quantization) | Extras disponibil; runda 4 | 3,4,20 |
| [ocr](https://hysenlabs.com/learn/ocr) | Pagina accesibila; extras insuficient, comparatie terminologica | 21 |
| [onnx](https://hysenlabs.com/learn/onnx) | Extras disponibil; runda 4 | 3,4,20 |
| [prompt-injection](https://hysenlabs.com/learn/prompt-injection) | Pagina accesibila; extras insuficient, comparatie terminologica | 17–19 |
| [reranking](https://hysenlabs.com/learn/reranking) | Pagina accesibila; extras insuficient, comparatie terminologica | 8 |
| [rag](https://hysenlabs.com/learn/rag) | Pagina accesibila; extras insuficient, comparatie terminologica | 8 |
| [rlhf](https://hysenlabs.com/learn/rlhf) | Pagina accesibila; extras insuficient, comparatie terminologica | 2 |
| [self-hosting](https://hysenlabs.com/learn/self-hosting) | Extras disponibil; runda 4 | 3,4,20 |
| [semantic-search](https://hysenlabs.com/learn/semantic-search) | Extras disponibil; runda 4 | 8 |
| [speculative-decoding](https://hysenlabs.com/learn/speculative-decoding) | Extras introductiv consultat anterior | 3,4,20 |
| [speech-to-text](https://hysenlabs.com/learn/speech-to-text) | Extras disponibil; runda 4 | 21 |
| [structured-output](https://hysenlabs.com/learn/structured-output) | Extras disponibil; runda 4 | 6,7 |
| [text-to-speech](https://hysenlabs.com/learn/text-to-speech) | Extras disponibil; runda 4 | 21 |
| [transformer](https://hysenlabs.com/learn/transformer) | Extras disponibil; runda 4 | 2 |
| [vector-database](https://hysenlabs.com/learn/vector-database) | Extras disponibil; runda 4 | 8 |
| [vram](https://hysenlabs.com/learn/vram) | Pagina accesibila; extras insuficient, comparatie terminologica | 3,4,20 |
| [word-error-rate](https://hysenlabs.com/learn/word-error-rate) | Extras disponibil; runda 4 | 21 |
| [world-model](https://hysenlabs.com/learn/world-model) | Inaccesibil prin browser; verificare individuala nefinalizata | 2 |

## Contract pentru editia bilingva

- RO ramane sursa de referinta pentru aceasta migratie. EN este traducerea integrala revizuita, nu un rezumat. Pastreaza toate capitolele, anexele, figurile, exemplele, codul si identificatorii bibliografici; localizeaza textele, legendele, navigatia, cautarea, paginile administrative si articolul EGM. Nu se traduc identificatorii de cod.
- Ambele limbi au aceeasi editie si aceeasi data de publicare. Editia propusa 1.3.0 se aplica o singura data, la publicare conform release.py; nu se rescriu arhivele vechi.
- EN implicit la radacina Pages, RO sub /ro/. Selector persistent in antet dreapta, vizibil desktop si mobil, EN 🇬🇧 / RO 🇷🇴, cu etichete accesibile si focus de tastatura. Steagurile insotesc, nu inlocuiesc denumirile limbilor.
- Recomandare de implementare: doua build-uri MkDocs Material cu configuratii si directoare de limba separate, nav si search localizate, aceeasi tema Tech; combinare controlata a output-urilor. Ruta echivalenta se obtine dintr-un manifest stabil de identificatori ai paginilor, nu prin traducerea mecanica a URL-ului. Linkurile RO istorice fara prefix primesc redirect catre pagina RO corespunzatoare (sau o politica de migrare documentata acolo unde ruta coincide cu EN). Pagini echivalente cu canonical self si hreflang en/ro/x-default; sitemap valid. Fara fallback tacut la texte netraduse.
- PDF-uri distincte RO si EN, download curent si arhiva istorica distincta, generate din aceeasi revizie. Pastreaza URL-ul vechi al PDF-ului RO. Actualizeaza README, pagina principala, changelog, metadate, manifest, automatizarea arhivei si regulile de validare Studio; niciun generator nu are voie sa suprascrie traducerea.
- Inainte de deschiderea PR-ului final: inventar 100% reconciliat, surse confirmate pentru afirmatii, glosar deduplicat si sortat, referinte rezolvabile, paritate RO/EN per capitol, linkuri interne, build strict in ambele limbi, PDF-uri inspectate, teste de regresie, verificari mobile/desktop, navigare prin selector pe pagini profunde, compatibilitate cu URL-urile vechi, simulare release/arhivare, raport de dovezi. Nu porni Actions manual pentru a masca lipsa testelor locale.


## Runda 2 - 7 decembrie 2026

PR #42 a fost integrat; publicarea a esuat din cauza divergentei Studio. Reconcilierea este pregatita separat in PR #43. Pe ramura editoriala derivata din reconciliere, au fost consultate extrase din toate cele 27 de lectii din modulele 03–06, inclusiv pasaje din corpul lectiilor, nu doar titlurile. Nu sunt declarate citite integral si nu au fost reproduse experimentele. Pentru decizia pe fiecare sursa, consultarile primare si limite, vezi [raportul rundei 2](hysenlabs-1.3-round2.md). Integrarea: 12 extensii in sectiuni existente, studiul de caz 21.11, 8 definitii, S75–S92; traducerea EN de lucru este in `hysenlabs-1.3-round2-en.md`. Statistica de la inceputul documentului descrie runda initiala, nu totalul curent. Mai raman verificarea individuala a restului materialelor, traducerea integrala, site-ul bilingv si build-urile.

## Runda 3 - starea curenta

PR-urile #43 si #44 sunt integrate, publicarea 1.2.11 a reusit. Runda 2 si runda 3 sunt integrate intr-o ramura editoriala derivata din main la commitul `22feb7e34bd3`. Changelog-ul BOOK-0271 este pastrat, studiul de caz 21.11 foloseste BOOK-0272. Sunt consultate extrase din corpul a 14 lectii suplimentare din modulele 07-11. Cele sase sectiuni extinse, 11 definitii noi si S93-S99 sunt sincronizate cu Studio. Total fata de baza initiala: 12 subsectiuni noi, 18 extensii ale sectiunilor (unele in subsectiuni deja adaugate), 37 definitii adaugate, 99 referinte bibliografice si 272 fragmente. Generatorul actual accepta identificatori cu doua cifre; sursele urmatoare necesita extinderea si testarea parserului, fara renumerotarea referintelor existente. Vezi [raportul rundei 3](hysenlabs-1.3-round3.md) si [traducerea de lucru](hysenlabs-1.3-round3-en.md). Lectura integrala, auditul lexiconului, traducerea integrala si site-ul bilingv nu sunt finalizate. Verificarile CI ale acestei ramuri raman necesare.

## Runda 4 - Lexicon si glosar

Baza: editia 1.2.13. Toate cele 82 URL-uri distincte de Lexicon au fost incercate in rundele de audit; 51 accesibile (24 cu extrase in runda 4, 23 cu text insuficient, 4 cu extrase anterioare), 31 inaccesibile. Nu echivaleaza cu lectura integrala. 172 definitii pastrate, 29 noi, 201 total, reordonate alfabetic. S100-S112, cinci sectiuni extinse, manifest sincronizat. Vezi [raportul rundei 4](hysenlabs-1.3-round4.md) si [traducerea completarilor](hysenlabs-1.3-round4-en.md). Auditul complet al materialelor inaccesibile si lectura aprofundata a textelor insuficiente raman deschise. Traducerea integrala si site-ul bilingv nu sunt finalizate.
