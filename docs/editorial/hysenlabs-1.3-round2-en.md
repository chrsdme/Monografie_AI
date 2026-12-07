# English working translation - round 2 additions

Draft only. These are the English counterparts of the newly integrated Romanian paragraphs, identified by their destination sections. They are not a complete translated monograph. Source IDs correspond to the Romanian manuscript's bibliography.

### Insert in 4.5

A summary may preserve a conclusion while losing its evidence or dependencies. Before compacting history, keep control messages, pending operation identifiers and tool results that must remain associated with their calls separately. Do not arbitrarily discard individual messages from a call-and-result exchange. When rebuilding context from a summary, distinguish confirmed facts, inferences and items requiring a fresh source check. The policy depends on the API interface, and the application can maintain state outside the model. [S88].

### Insert in 7.5

A tool contract must be intelligible both to the model and to the program that validates it. The name identifies the operation; the description explains when it should and should not be used; parameters have types, permitted values and limits. For example, read_invoice(invoice_id) returns only the necessary data and a source identifier, not the entire database. A controlled error can include a code such as NOT_FOUND or INVALID_ARGUMENT and safe recovery guidance. Do not expose raw exceptions, secrets or internal paths. Schema constraints do not replace server-side validation and authorisation. Evaluate tool selection, argument validity and the operation's outcome separately. [S10, S77].

### Insert in 8.12

When seeking one piece of evidence per question, hit rate@k is the proportion of questions with at least one relevant item among the first k results. Where several items are relevant, Recall@k measures the fraction of them retrieved; the two metrics are not generally equivalent. Mean Reciprocal Rank (MRR) measures the position of the first relevant result: average 1/rank, using zero when no relevant item is found within the evaluated range. Original example: for four questions, the first relevant result appears at positions 1, 2, 5 and is absent from the top five. Hit rate@5 = 75%, while MRR@5 = (1 + 1/2 + 1/5 + 0)/4 = 0.425. MRR does not measure the quality of every retrieved item. [S75, S87].

### Insert in 8.14

A follow-up such as "what about the asynchronous version?" lacks enough information for independent retrieval. The application can construct an explicit query from authorised history, for instance "configuring the timeout for the asynchronous HTTP client". Retain the original and rewritten queries to diagnose unintended changes of intent. With an English document collection, Romanian questions can be retrieved using multilingual embeddings, translated technical terms or both; compare them on real questions in both languages. Preserve function names and identifiers exactly.

A bi-encoder can compute document vectors in advance and compare them with a query vector. A cross-encoder scores the query-document pair jointly and can rerank a small candidate set. It is typically more expensive per candidate; choose the model and candidate count through evaluation. In a 20-question experiment, Hysen Labs reported that combining lexical and vector rankings did not always improve the first relevant result's position. This is collection-specific evidence, not a general argument against hybrid search. [S75, S76, S86].

Rebuild or update the index when documents, chunking rules, the embedding model or vector representation change. Do not automatically reuse vectors computed with a different model or configuration.

### Insert in 10.4

The loop can be tested before spending tokens. A simulated model returns a predetermined sequence: a valid call, invalid arguments, an unknown tool, an incomplete result and a final answer. Test whether the program enforces limits, preserves call identifiers, avoids unauthorised operations and reaches the correct state. Add a case where the model repeatedly requests the same operation; it passes only if the harness stops at its configured limit. A simulated model tests application logic, not the real model's task-solving ability. Live model evaluation remains a separate stage. [S78].

### Insert in 12.5

Planning and review have costs and side effects. A review can correct a reference while introducing a conclusion that is more categorical than the original evidence. A Hysen Labs experiment on a documentation task reports exactly this pattern. Do not generalise that experiment's costs to other models or projects. Assess the revised answer against the original criteria, checking that limitations, citations and already confirmed facts have not been lost. [S79].

### Insert in 14.7

Limit concurrency at each resource, not only by agent count. A worker may itself use several threads in a compute library, and multiple processes may multiply that count. When embedding or reranking requests compete for the same CPU, oversubscription and long queues become more likely. Measure utilisation, latency and throughput before choosing thread limits, semaphores, batching or a separate inference service. A lock serialising access may solve a local implementation issue; it is not a universal solution. [S80].

### Insert in 16.4

A distributed trace has a common trace_id and each observable operation has a span_id; child operations can identify their parent span. In parallel execution, span durations can overlap: their sum is not user-observed elapsed time. For investigation, record final status, error category, model and configuration versions, reported usage and timing indicators. Do not automatically record all arguments and results in plaintext. Filter telemetry before export and apply access and retention rules. [S12, S90].

### Insert in 17.12

An educational example shows why the denominator matters: in a Hysen Labs experiment, the evaluator agreed with the author's labels in 36 out of 36 cases, but only two answers were wrong. The result describes this dataset and these labels; it does not establish 100% general error-detection ability. Prepare deliberately incorrect examples, partially correct examples and valid alternatives that do not match the reference wording. Measure false acceptances and false rejections by category. [S81].

### Insert in 18.5

Output filters are harder to implement with streaming. If a sensitive value is split across fragments, checking each fragment separately can miss it. Validate output before publication or retain enough data for the detection rules, with a memory limit and timeout. Neither line-based filtering nor regular expressions guarantee detection of every secret; keep sensitive data out of context unless needed and authorised. [S82].

In a web service, the browser must not decide which messages carry system authority or which tool results are authentic. The server reconstructs privileged messages and validates roles, lengths and session identity. An intent classifier can reject out-of-scope requests, but action authorisation remains separate. A local demonstration with input and output filtering is not automatically ready for the internet: authentication, consumption limits, isolation and security testing are necessary. [S83, S09].

### Insert in 19.7

An SDK may already retry automatically. Wrapping it in another retry mechanism can multiply request counts. For example, three SDK attempts repeated four times by the application allow up to 12 attempts, not seven. Define a shared attempt and total-time budget, a concurrency limit, backoff with jitter and a policy for Retry-After when provided. HTTP 429 signals rate limiting, but neither that status nor a timeout automatically authorises repeating an operation with external effects. Once a streamed response is displayed, restarting generation may duplicate already delivered text; retain a partial-response state and use an explicit recovery policy. [S84, S85, S89].

### Insert in 20.5

A final-response cache differs from prompt caching and a KV cache. If answers are reused, the cache key must distinguish requester identity and permissions, the data and its version, model configuration and task type. Identical question text is insufficient: "what is the balance?" may have different answers for two customers. Apply expiry or invalidation to changing information; do not automatically reuse results of operations with external effects. Assess every cost optimisation with the same quality and security tests. [S91].

### 21.11. Case study H: a software documentation assistant in four stages

A public Hysen Labs course presents an assistant called RepoBot, developed incrementally to answer questions about the HTTPX library. We use it as an educational example, not a product recommendation or an independent benchmark. The author reports tests conducted in September 2026 using a limited number of questions and model configurations. [S76, S80, S83, S92].

| Stage | What we add | What to verify before proceeding |
|---|---|---|
| 1. Conversation | CLI, history, streaming, retries and usage accounting | Known answers, including questions without a reliable answer |
| 2. Retrieval | Versioned documentation, index, search and citations | Retrieval and faithfulness, measured separately |
| 3. Agent | Read access to source code and tool selection | Provenance, step limits and behaviour when evidence is missing |
| 4. Service | Web API, validation, telemetry, input and output filters | Regression tests, security, isolation, authentication and budget |

A question about a function may be answered by documentation, source code or only by a test executed against the particular version. Documentation and source code must correspond to the same version. When an answer is inferred from implementation, identify the file, revision and relevant lines; do not treat inferred behaviour as an executed test.

Exercise: prepare questions about a small project you know. Include documentation questions, behaviours requiring source-code verification, missing information and requests beyond authorised permissions. Keep the same regression suite between stages, but also reserve new cases. For each stage, report correctness, sources, cost, latency and failures. Do not add autonomy simply because a framework permits it.

## Glossary additions

- **Bi-encoder:** An architecture that encodes the query and document separately into comparable vectors.
- **Response cache:** Storage of a reusable response subject to explicit identity, version and validity conditions.
- **Cross-encoder:** A model that evaluates a query and candidate jointly, for example for reranking.
- **Hit rate@k:** The proportion of questions with at least one relevant result among the first k positions.
- **MRR (Mean Reciprocal Rank):** Mean reciprocal rank of the first relevant result, using zero when none appears within the evaluated range.
- **Query rewriting:** Reformulating a search query while preserving original intent, entities and constraints.
- **Retry budget:** A cumulative limit on attempts and resources for controlled operation retries.
- **Span:** An individual operation within a trace, with an identifier, duration and optional parent relationship.

## References S75–S92

- **[S75]** Hysen Labs (2026). *Hybrid search and reranking.* https://hysenlabs.com/course/04-rag/04-hybrid-rerank (accessed 7 December 2026).
- **[S76]** Hysen Labs (2026). *Project: teaching the assistant the project docs.* https://hysenlabs.com/course/04-rag/07-project-repobot-v2 (accessed 7 December 2026).
- **[S77]** Hysen Labs (2026). *How to design tools.* https://hysenlabs.com/course/05-agents/03-tool-design (accessed 7 December 2026).
- **[S78]** Hysen Labs (2026). *Writing an agent loop by hand.* https://hysenlabs.com/course/05-agents/02-agent-loop (accessed 7 December 2026).
- **[S79]** Hysen Labs (2026). *Planning and self-checking.* https://hysenlabs.com/course/05-agents/04-planning-reflection (accessed 7 December 2026).
- **[S80]** Hysen Labs (2026). *Project: a Q&A assistant that reads the source.* https://hysenlabs.com/course/05-agents/09-project-repobot-v3 (accessed 7 December 2026).
- **[S81]** Hysen Labs (2026). *Using a model as the judge.* https://hysenlabs.com/course/06-production/02-llm-judge (accessed 7 December 2026).
- **[S82]** Hysen Labs (2026). *Guardrails: keeping out what shouldn't get in or out.* https://hysenlabs.com/course/06-production/05-guardrails (accessed 7 December 2026).
- **[S83]** Hysen Labs (2026). *Project: deploying the Q&A assistant.* https://hysenlabs.com/course/06-production/06-project-repobot-v4 (accessed 7 December 2026).
- **[S84]** Fielding, R., Nottingham, M. and Reschke, J. (2022). *RFC 9110: HTTP Semantics.* https://www.rfc-editor.org/rfc/rfc9110.html (accessed 7 December 2026).
- **[S85]** Nottingham, M. and Fielding, R. (2012). *RFC 6585: Additional HTTP Status Codes.* https://www.rfc-editor.org/rfc/rfc6585 (accessed 7 December 2026).
- **[S86]** Sentence Transformers (n.d.). *Cross-Encoders.* https://sbert.net/examples/cross_encoder/applications/README.html (accessed 7 December 2026).
- **[S87]** Hysen Labs (2026). *Vector search from scratch.* https://hysenlabs.com/course/04-rag/03-vector-search (accessed 7 December 2026).
- **[S88]** Hysen Labs (2026). *Multi-turn chat: the model remembers nothing.* https://hysenlabs.com/course/03-llm-apps/01-conversation (accessed 7 December 2026).
- **[S89]** Hysen Labs (2026). *Errors, retries, rate limits and cost.* https://hysenlabs.com/course/03-llm-apps/04-errors-and-cost (accessed 7 December 2026).
- **[S90]** OpenTelemetry (n.d.). *Traces.* https://opentelemetry.io/docs/concepts/signals/traces/ (accessed 7 December 2026).
- **[S91]** Hysen Labs (2026). *Cutting cost and latency.* https://hysenlabs.com/course/06-production/04-cost-latency (accessed 7 December 2026).
- **[S92]** Hysen Labs (2026). *Project: the first version of the Q&A assistant.* https://hysenlabs.com/course/03-llm-apps/05-project-repobot-v1 (accessed 7 December 2026).
