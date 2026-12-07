# From AI conversations to verifiable agentic systems

## English working translation of the new technical sections

**Draft only.** This file translates the eleven new sections added to the Romanian manuscript in commit cab230ba6b21b0516d4e2f7d5a1647ed78182994. It is not the complete English edition. Section identifiers and source identifiers are preserved for subsequent integration.

### 2.6. How a neural network learns

A neural network is a parameterised function. During training, it produces predictions, a loss function measures the discrepancy from the objective, and an optimisation algorithm adjusts its parameters. Consider the simple example y = wx + b. If x = 2, the target is 6, w = 1 and b = 0, the prediction is 2. The squared loss is 16. The derivative of the loss with respect to w is -16, and with respect to b it is -8. A gradient descent step with a learning rate of 0.1 gives w = 2.6 and b = 0.8. For this particular example, the new prediction is 6. This is an illustrative calculation on a single example, not evidence that the model generalises.

In multilayer networks, backpropagation computes gradients using the chain rule; the optimiser uses them to update the parameters. These are not synonymous operations. A separate validation set helps detect overfitting: a network may learn its training examples extremely well yet perform poorly on new examples. A separate held-out test set is useful for the final evaluation. [S60, S61].

### 2.7. From tokenisation to the Transformer

A Byte Pair Encoding (BPE) tokenizer constructs units by repeatedly merging frequent pairs. Byte-level BPE starts with bytes; not all BPE variants are byte-level, and BPE is not the only tokenisation method. Vocabulary and segmentation rules vary between models. [S62].

In a Transformer, attention combines representations according to the compatibility between queries (Q) and keys (K), using values (V). The classical form is softmax(QK^T / sqrt(d_k)) V. Multi-head attention provides several projections in parallel; positional information allows different token orders to be distinguished. In an autoregressive decoder, a causal mask prevents access to future tokens when training for next-token prediction. Not every Transformer model is an autoregressive decoder. [S01].

During pretraining, a model may use the next token of a training sequence as its target. Cross-entropy penalises low probabilities assigned to the target. For autoregressive models, perplexity is the exponential of the average logarithmic loss per token, using natural logarithms. It is useful for controlled comparisons, but results obtained with different tokenizers or data distributions are not directly comparable. Low perplexity does not imply factual accuracy, security or agentic usefulness. [S60, S63].

### 2.8. How the next token is selected

The model produces scores called logits. Softmax converts them into a probability distribution. For temperature T > 0, we can apply softmax(logits / T). A low temperature accentuates differences between scores; a high temperature reduces them. Greedy decoding chooses the highest-probability candidate; top-k restricts the candidates to k, while top-p retains a set of candidates with cumulative probability mass of at least p. The precise parameters and the order in which filters are applied depend on the inference engine.

Original example: for candidates A, B and C with probabilities 0.6, 0.3 and 0.1, top-k=2 removes C. After renormalisation, A has probability 2/3 and B has probability 1/3. With top-p=0.8, the first two candidates suffice. A temperature of zero does not guarantee bit-for-bit reproducibility across platforms: the implementation, hardware and service version matter. [S64].

### 2.9. Fine-tuning, LoRA and QLoRA

Fine-tuning modifies parameters according to training data and an objective. It is an option for adapting behaviour, but not an automatic substitute for access to up-to-date documentation. Instructions, examples and RAG are worth evaluating first.

LoRA freezes the base matrix W and trains a low-rank correction of the form BA, usually with a scaling factor. For a 4096 x 4096 matrix W and rank r=8, A and B contain a combined 65,536 parameters, compared with 16,777,216 in W (about 0.39%). This calculation concerns one adapted matrix, not the entire model or its total memory consumption. QLoRA uses a frozen quantised base model and trainable LoRA adapters. Quality must be measured on separate datasets, including previous tasks, to detect regressions. [S65, S66].

Mixture of Experts (MoE) uses internal routing to select expert subnetworks, usually for each token. It does not mean that multiple agents negotiate tasks. The number of parameters activated at a given step and the total number of parameters are distinct quantities; memory requirements cannot be inferred from active parameters alone. [S67].

### 3.6. Local infrastructure: weights, memory and serving

An open-weight model makes its weights available under the terms of its licence. This label does not automatically imply redistribution rights, access to training data or compliance with the OSI Open Source AI Definition. Check the licences for the model, code and materials separately. [S68].

Quantisation reduces the precision of certain numerical representations. The theoretical lower-bound weight storage for a seven-billion-parameter model is 14 GB at 16 bits and 3.5 GB at 4 bits (decimal units). Actual deployments also require metadata, quantisation scales, buffers, activations and a KV cache. In addition, tensors do not necessarily share the same storage precision. A file that fits in VRAM does not guarantee that the desired context length and concurrency can be served.

GGUF is a format for storing model tensors and metadata, not a quantisation method. An inference server loads the model and manages requests, memory and execution scheduling. Ollama and vLLM are examples of tools with different operational objectives; compatibility depends on the model, backend and hardware. CUDA is NVIDIA's parallel computing platform, not a universal requirement for local inference. [S69, S70].

### 3.7. Streaming and completing an API request

Streaming allows an application to display fragments before generation finishes. It does not guarantee a shorter overall duration. We distinguish time to first token (TTFT) from total duration and generation rate. Fragments may contain incomplete text, partial structured data or incomplete tool arguments. The application assembles and validates the complete message before any external action; it must not execute partial JSON. If the connection is interrupted, the state must explicitly remain incomplete. Check the event format, token accounting and completion signals in the documentation for the API in use. [S59, S60].

### 4.7. KV cache and the cost of context

During autoregressive generation, a KV cache retains the key and value tensors for previously processed tokens. The inference engine therefore does not have to recompute them for every new token. This is not semantic memory, nor is it the same thing as a commercial billing mechanism for reusing prefixes.

For a standard architecture, a simplified cache memory estimate for one sequence is: 2 x number_of_layers x number_of_tokens x number_of_KV_heads x head_dimension x bytes_per_element. For example, 32 layers, 4,096 tokens, eight KV heads, a head dimension of 128 and two bytes per element give 536,870,912 bytes (512 MiB). Concurrency, allocation, attention windows and cache formats may change actual requirements.

FlashAttention reduces traffic between levels of GPU memory when computing exact attention (subject to numerical rounding differences). PagedAttention arranges KV cache memory in blocks to limit fragmentation and waste during serving. These are different optimisations. Speculative decoding proposes tokens and verifies them using a target model; the exact algorithm can preserve the target distribution. The speed-up depends on acceptance rates and verification cost. [S70, S71, S72].

### 8.14. Document segmentation and citation verification

A chunk is a fragment that can be indexed. Fixed-size segmentation simplifies implementation but may split a table or explanation. Structure-aware segmentation better preserves local relationships, although long chapters require additional limits. A Markdown parser must distinguish actual headings from text inside code blocks. There is no universally optimal chunk size: compare strategies on the same collection and questions. [S60].

To produce evidence-based answers, assign each fragment an identifier, version and location within its source. A syntactically valid citation only establishes that the identifier exists; a separate check is required to determine whether the fragment supports the claim. If the documents do not contain the information, the system must be able to report missing evidence rather than invent a reference. Retrieval and answer evaluation are separate: Recall@k measures the proportion of relevant documents retrieved in the first k results, while answer correctness and faithfulness evaluate the use of retrieved information. [S27, S60].

### 17.12. A model as judge: checking the evaluator

An LLM-as-a-judge can compare responses against a rubric, but it also makes mistakes. The evaluator may favour longer answers, particular positions in a comparison or styles resembling its own output. Calibration requires examples independently labelled by humans, separate tuning and test sets, reversing the order of comparisons and reporting disagreements. [S73].

Illustrative example: if the evaluator and a human agree on 90 out of 100 cases, raw agreement is 90%, not the evaluator's universal accuracy. If only two examples represent serious errors and both are missed, raw agreement conceals a critical failure. Report results by category and retain deterministic checks for requirements that can be tested in code.

### 18.9. External content, persistent memory and approval

A retrieved document or tool result may include seemingly legitimate instructions for the agent. External data remains data; it does not grant execution authority. Writing to persistent memory has long-term effects and must be treated differently from reading it. Validation includes provenance, user identity, information type and permission to modify it.

An educational experiment from Hysen Labs uses simulated calls and a simulated operator who rejects unwanted operations. The results describe the tested configuration; they do not establish that a model or human approval is universally effective. In production, approval must be bound to the specific action, its parameters, the requester's identity and an expiry period. The application checks these conditions independently of the model. [S09, S35, S74].

### 20.7. Measuring an inference service

For a shared service, measure prefill (processing the input), decode (generating new tokens), TTFT, token generation rate and overall duration separately. A single tokens-per-second figure may conceal long queues or poor performance under concurrency. Report median and percentile latencies, input and output lengths, the model, precision, hardware and number of concurrent requests. Compare configurations using the same tasks and verify quality, not just speed. [S70].

Batching allows several requests to be processed together, but may change individual latency. A model gateway may manage authentication, routing, limits and usage accounting; it is not the same as the inference server performing computation. Routing to a cheaper model must depend on evaluation results and security and privacy constraints, not merely its price per token.

## New glossary entries

- **Backpropagation:** gradient calculation through network layers using the chain rule.
- **BPE (Byte Pair Encoding):** tokenisation method based on repeatedly merging frequent pairs; byte-based variants exist.
- **FlashAttention:** algorithm for computing attention with reduced traffic between GPU memory levels.
- **GGUF:** format for storing model weights and metadata, usable with certain inference engines.
- **Gradient descent:** updating parameters in the direction opposite to the loss gradient, using a learning rate.
- **KV cache:** storage of previous tokens' key and value tensors for autoregressive inference.
- **LoRA:** parameter-efficient adaptation through low-rank matrices while freezing the base weights.
- **Mixture of Experts (MoE):** architecture with subnetworks selected by internal routing, not agent orchestration.
- **Open-weight:** a model whose weights are available under certain licence terms; this does not automatically imply Open Source AI.
- **Overfitting:** excessive adaptation to training data, with poor generalisation to new data.
- **PagedAttention:** organising KV cache memory in blocks to make serving memory-efficient.
- **Perplexity:** exponential of the average logarithmic loss per token; dependent on tokenisation and data.
- **QLoRA:** LoRA adaptation of a frozen, quantised base model.
- **Speculative decoding:** accelerated generation through proposing and verifying multiple tokens; an exact variant can preserve the target model's distribution.
- **Streaming:** incremental delivery of results before a request completes.
- **Top-k / top-p:** filtering generation candidates by maximum count or cumulative probability mass, respectively.
- **TTFT (time to first token):** elapsed time before receiving the first generated token.
- **VRAM:** graphics accelerator memory available for weights, cache, activations and other data.

Source identifiers S01–S74 refer to the bibliography of the Romanian working manuscript. A complete, localised bibliography will be included in the final English edition. This working translation has not been incorporated into the production site.
