# Elephant-Goldfish Model: why an agent with memory needs reviewers without conversation history

*Published: 26 October 2026 | Author: chrsdme | Topic: AI agents, software design, verification*

> **Central idea:** an AI agent familiar with a project can create a good specification, but should not be the only one to evaluate it. Deliberately separating design from criticism may uncover problems before code is written.

On 22 October 2026, Google publicly introduced the **Elephant-Goldfish Model (EGM)**, an open-source approach to *Spec-Driven Development* (SDD). Google claims that thousands of engineers use it internally. This figure is a claim by the project's authors, not an independent evaluation [S45].

What is new? Not a larger language model, but a process in which context and critical evaluation are managed separately.

## 1. The problem: AI can implement a poorly defined idea very quickly

A common flow is: requirement -> generated code -> test -> correction -> new code. It can work extremely well for a simple change. In complex projects, however, an agent may coherently implement an incorrect interpretation of a requirement.

Risks arise when rules remain only in discussions, when the same agent confirms its own assumptions and when documentation no longer reflects subsequent changes. Passing a set of tests alone does not demonstrate that the user's objective was correctly understood.

EGM moves some criticism ahead of implementation. It does not promise to eliminate defects. It attempts to reduce the number of decisions made on assumptions [S45], [S47].

## 2. Three distinct roles

### Elephant: the agent that builds understanding

**Elephant** is an AI session with access to relevant context: the codebase, architecture, documentation, rules, objectives and previous decisions. It asks questions, analyses alternatives and drafts the design. During design it follows the rule **do not write feature code**. It may, however, inspect existing code to understand constraints [S45], [S46].

### Goldfish: the reviewer without conversation history

**Goldfish** starts in an isolated session. It does not automatically receive the discussion history between user and Elephant; it receives the specification, evaluation instructions and, where relevant, authorised code or other evidence.

Here, *zero-context* does not mean a lack of all information. It means the absence of conversational context that might allow the reviewer to silently fill gaps in the document. If the specification is ambiguous, the reviewer must flag this rather than assume what the author intended [S46].

### The human: accountable for final decisions

The developer accepts or rejects findings, decides trade-offs and approves implementation. AI-generated criticism is not automatically correct. Agents may miss defects, raise false alarms and share reasoning errors.

## 3. How the workflow proceeds

The method has three central phases. The official repository also includes auxiliary tools [S46], [S47].

| Stage | Purpose | Result |
| --- | --- | --- |
| **Bootstrap** (optional) | Map existing code and project rules | Documentation of components and dependencies |
| **Brainstorm** | Clarify the problem, boundaries and alternatives | *Concept brief*, summarising intent and requirements |
| **Draft** | Turn the concept into a technical specification | Design document with architecture, interfaces, alternatives and acceptance criteria |
| **Review** | Critically test the specification in isolated sessions | Classified findings and correction decisions |
| **Implementation** | Build from the approved specification | Code and tests requiring actual verification |
| **Drift Report** (optional, later) | Compare documentation with current code | Possible deviations requiring analysis |

The main documented commands are `/egm-brainstorm`, `/egm-draft` and `/egm-review`, with additional commands including `/egm-bootstrap` and `/egm-drift-report`. Exact syntax may vary between environments [S46].

### Goldfish Protocol: three distinct checks

**Comprehension Check.** An agent without discussion history explains the design in its own words. If it cannot correctly describe the purpose, flows and dependencies, the document may contain gaps.

**Antagonistic Review.** A group of reviewers actively looks for logical errors, edge cases, hidden dependencies and simpler alternatives. Automatic approval is not the objective.

**Implementation Readiness Check.** A reviewer checks whether the implementer has the concrete information needed: files, interfaces, data structures, error behaviour, acceptance criteria and tests [S45].

Findings return to the specification author, who corrects them or rejects them with reasons. For a simple problem, the method may be applied selectively without all stages.

## 4. Example: online reservations

The initial requirement sounds straightforward: "The user selects a seat, pays and receives confirmation."

An agent in a hurry may immediately generate the page and API. A specification-oriented process should first clarify:

- What happens if two customers select the same seat simultaneously?
- How long is a seat held before payment confirmation?
- What happens if payment succeeds but the server loses the response?
- How do we prevent duplicate reservations or charges when a request is retried?
- Who reconciles a transaction in an unclear state?

These questions can yield testable rules: conflict-free reservations, idempotent operations, expiry of temporary holds and reconciliation after errors. These are **illustrative examples created for the article**, not results of an EGM experiment.

The practical benefit is not the number of findings an agent produces. It is turning justified findings into verifiable decisions and tests.

## 5. Applying the idea without installing a plugin

The principles can be reproduced using two separate AI sessions.

**Session A, design.** Supply project context, clarify objectives, list constraints, alternatives and failure scenarios. The result must be a specification document, not just a conversation summary.

**Session B, evaluation.** Open a new session. Supply only the final document, audit rules and necessary evidence. Request three checks: explain the design, actively look for defects and evaluate implementation readiness.

For each finding, request the affected passage, reason, possible consequence, severity and proposed correction. Return findings to the design session and modify the specification only after analysis.

Separating conversations reduces one source of review contamination; **it does not guarantee cognitive independence** between models or reviewer correctness. Testing and human review remain mandatory.

## 6. Official plugin and development environments

The repository [S46] documents integration with several environments, including Claude Code and OpenAI Codex.

For Claude Code, the documented commands are:

```text
claude plugin marketplace add google/elephant-goldfish-model
claude plugin install egm@egm
```

For Codex:

```text
codex plugin marketplace add google/elephant-goldfish-model
codex plugin add egm@egm
```

These commands come from documentation consulted on 26 October 2026. Whether they work depends on the version and configuration of the program used. The repository is available under **Apache 2.0**, but explicitly states that it is not an officially supported Google product [S46].

Do not automatically install tools or scripts in important projects without inspecting which files they modify and which permissions they request.

## 7. The same metaphor, a different problem: agent memory

The terms "elephant" and "goldfish" are also used to compare agents retaining state with those lacking persistent memory. **This topic is distinct from EGM.**

In EGM, the absence of conversation history is an intentional property of the reviewer.

In agent memory architecture, the objective is to retain and retrieve correct information across sessions: facts, decisions, events, rules and relationships. A model does not automatically acquire persistent memory merely by receiving a long prompt.

We can distinguish three useful categories:

- **Episodic memory:** what happened and when, for example a decision made during a meeting.
- **Semantic memory:** consolidated facts, entities and relationships.
- **Procedural memory:** reusable rules, procedures and steps.

Vector search can retrieve semantically similar passages using *embeddings*. A **knowledge graph** can explicitly represent relationships between people, projects, decisions and sources. The two techniques can complement each other rather than being mutually exclusive alternatives [S26], [S48], [S49].

### Why time matters

Information may be correct in March and outdated in October. Durable memory needs not only relationships but **temporal validity**: when a relationship was true and when the system learnt of it.

The Zep and Graphiti paper presents a temporal graph architecture for agent memory. Performance results reported by the authors must not be confused with independent certification of all applications [S48].

EGM and persistent memory may be combined: Elephant can consult a durable knowledge base, while Goldfish receives only the specification and permitted evidence. This is an **architectural possibility**, not a mandatory plugin requirement.

## 8. Where it helps and where it complicates matters

**It may help** with architectural changes, data migrations, integration of several services, authentication, payments or features with difficult-to-reverse effects. Requirements clarification and separate evaluation can reduce the risk of implementing misunderstood intentions.

**It may be excessive** for a local, well-bounded correction. Each session adds cost, time and findings requiring evaluation. A Goldfish may produce false positives, and several reviewers may repeat the same error. Documentation may become unnecessarily long.

Google's guide explicitly recommends using skills selectively and avoids requiring the entire process for a simple bug [S47].

## 9. Practical recommendations

Start with a small document: objective, boundaries, dependencies, critical scenarios, edge cases and acceptance criteria. Give it to a separate reviewer. Retain only findings with evidence and explicit consequences.

If the project is complex, add the official brainstorm, draft, review and drift-checking phases. If it is simple, a single well-defined review may suffice.

**The principle worth remembering:** information should be retained when it supports project continuity and isolated when it would unduly influence verification. Neither memory nor the number of agents replaces real tests or developer judgement.

## 10. Sources and related reading

The complete sources are in the [monograph bibliography](../anexe/bibliografie.md). For this article:

- [S45] [Official Google announcement, 22 October 2026](../anexe/bibliografie.md#s45).
- [S46] [EGM repository, licence and instructions](../anexe/bibliografie.md#s46).
- [S47] [EGM usage guide](../anexe/bibliografie.md#s47).
- [S48] [Rasmussen et al., Zep and temporal graphs](../anexe/bibliografie.md#s48).
- [S49] [Bechberger, presentation on long-term memory](../anexe/bibliografie.md#s49).
- [S26] [Edge et al., GraphRAG](../anexe/bibliografie.md#s26).

For concepts introduced here, consult the [glossary](../anexe/glosar.md), and the chapters on [context](../partea-1/04-context.md), [RAG and memory](../partea-2/08-rag-memorie-cunostinte.md), [orchestration](../partea-3/14-orchestrare.md) and [agent evaluation](../partea-4/17-evaluare-trust-score.md).

*Methodological note: Google's claim about internal usage is attributed to the primary source; this article presents no original benchmarks and does not treat results from demonstration videos as independent evidence.*
