# Multi-agent orchestration: configurations and a practical example

A broad request need not lead to one session that reads everything, modifies everything and validates its own work. This example separates coordination, execution and verification while retaining evidence between instances.

[Download the agent examples (ZIP)](https://github.com/chrsdme/Monografie_AI/raw/main/resurse/agent_orchestration_generic_examples.zip){ .md-button .md-button--primary }
[Read the explanation in Chapter 14](../partea-3/14-orchestrare.md#1412-studiu-practic-orchestrator-worker-temporar-si-verificator-separat){ .md-button }

## Proposed workflow

```text
User -> MAIN / Orchestrator -> Task Packet
                                    |
                              Isolated worker
                                    |
                           files + checkpoint
                                    |
                             Separate verifier
                                    |
                        PASS / FAIL / NOT_VERIFIED
                                    |
                       MAIN: ACCEPTED / BLOCKED
```

MAIN maintains the requirements register and dependencies. A worker receives only information necessary for its task. A worker that has finished can be stopped; another worker reads the checkpoint to continue. MAIN does not automatically consume the entire worker transcript.

## Task contract

| Field | Example |
| --- | --- |
| ID | `T-001` |
| Objective | Correct input validation for login |
| Permitted files | `src/auth/`, `tests/auth/` |
| Prohibitions | No deployment, secrets or migrations |
| Acceptance | Existing tests and negative cases pass |
| Evidence | `evidence/T-001/` |
| Budget | Explicit turn, token and time limits |

The worker performs local checks and reports `CLAIMED_DONE`, `PARTIAL`, `BLOCKED` or `FAILED`. The verifier reports `PASS`, `FAIL` or `NOT_VERIFIED` for each criterion. Only the orchestrator applies acceptance policy. `DEFERRED` requires a reason and approval, and an open task does not become `DONE` merely because the agent says it has finished.

## Persistent state, not enormous conversations

```text
evidence/T-001/
  progress.md       # what was tried, what remains
  events.jsonl      # relevant events, with provenance
  test-summary.txt  # tests and verifiable results
```

A new agent must confirm the current state of files and tests, not automatically treat everything written by the previous agent as true. Avoid saving credentials, prompts containing secrets or unfiltered raw logs.

## Platforms and configurations

| Platform | Mechanism | Limitation to remember |
| --- | --- | --- |
| Claude Code | Markdown + YAML in `.claude/agents/` | `maxTurns` is not an operation budget |
| Codex | TOML in `.codex/agents/` | Options are not identical to Claude's |
| Anthropic Agent SDK | Programmatic subagent configuration | Actual permissions must be checked |
| OpenAI Agents SDK | Manager, agents as tools, handoffs | Handoffs may transfer previous context |
| Pydantic AI | Typed agents, Python delegation, usage limits | Acceptance workflow is implemented separately |
| LangGraph | State graphs and checkpoints | Criteria and permissions remain architectural decisions |

The ZIP package contains demonstrations and generic configurations, **not a production-ready system**. Adapt examples to installed SDK versions and project security policy.

## Recommended sequence

1. Define the requirement and acceptance criteria.
2. Start with one worker and one verifier, not ten artificial roles.
3. Checkpoint after relevant outcomes and before exhausting the budget.
4. Measure acceptance rate, retries, tokens and total cost.
5. Add parallelism only when tasks are independent and integration is tested.

**The important question is not how many agents we have, but whether one can be replaced without losing progress and evidence.**

## Official documentation

- [Claude Code: subagents](https://code.claude.com/docs/en/sub-agents)
- [Codex: multi-agent](https://developers.openai.com/codex/multi-agent)
- [OpenAI Agents SDK: orchestration](https://openai.github.io/openai-agents-python/multi_agent/)
- [Pydantic AI: multi-agent applications](https://pydantic.dev/docs/ai/guides/multi-agent-applications/)
- [LangGraph: persistence](https://docs.langchain.com/oss/python/langgraph/persistence)
