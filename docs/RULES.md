# Rule catalog

<!-- rules:count -->69 rules · 8 components<!-- /rules:count --> in the pack, grouped by component. Severity is `error` (block), `warning` (review), or `info`. The `scope` / `sign` / `stop` prefix on each rule ID is its architectural shift — see [Frameworks](FRAMEWORKS.md).

> **Counts are generated.** The numbers above are stamped by `scripts/count-rules.py` straight from the rule files, and CI fails if they drift. Don't hand-edit them.

Rules ending in `-ts` are TypeScript variants of a Python rule; `openai-agents-*` rules target the OpenAI Agents SDK.

Most rules are **detectors** — they flag a missing or broken control. A few are **positive-evidence** rules, marked with `pos` after the shift prefix in the id (`scope.pos.*`, severity `info`, mirroring the `artifact.pos.*` convention): they fire when a recommended control *is* present (e.g. a sandboxed executor, an explicit token budget), so a downstream consumer can mint deterministic "Verified" signal rather than inferring safety from a detector not firing. See [Contributing](CONTRIBUTING.md#positive-evidence-rules-scopepos--signpos) — this is a proposed convention introduced with the framework-coverage rules.

## Agent architecture — `rules/agent/`

| Rule | Lang | Severity | Flags |
|---|---|---|---|
| `scope.agent-without-bounded-loop` | py | warning | Agent loop with no `max_iterations` / `max_turns` bound — unbounded loop / denial-of-wallet (LangChain, LangGraph, CrewAI, LlamaIndex, OpenAI Agents) |
| `scope.agent-without-bounded-loop-ts` | ts | warning | Agentic LLM call with no `maxSteps` / `maxToolRoundtrips` cap — unbounded tool loops (Vercel AI SDK) |
| `scope.openai-agents-runner-without-max-turns` | py | warning | `Runner.run()` with no `max_turns` cap — unbounded agentic loop |
| `scope.llm-call-without-timeout` | py | warning | LLM API call with no timeout — denial-of-wallet from runaway requests |
| `scope.llm-call-without-timeout-ts` | ts | warning | LLM call with no `abortSignal` / timeout — denial-of-wallet from runaway requests |
| `scope.openai-agents-runner-without-timeout` | py | warning | `Runner.run()` with no timeout — denial-of-wallet if the model stalls |
| `scope.pydantic-ai-run-without-usage-limits` | py | warning | Pydantic AI `run_sync` / `run_stream` with no `usage_limits` — unbounded model-turn / token budget |
| `scope.dspy-react-without-max-iters` | py | warning | DSPy `ReAct` with no `max_iters` — relies on the default of 20 tool round-trips |
| `scope.google-adk-loop-without-max-iterations` | py | warning | Google ADK `LoopAgent` with no `max_iterations` — runs until escalation / indefinitely |
| `scope.smolagents-code-agent-unsandboxed` | py | error | smolagents `CodeAgent` on the default local executor — runs LLM-generated Python on the host (RCE) |
| `scope.smolagents-unsafe-authorized-imports` | py | warning | `CodeAgent` `additional_authorized_imports` grants `*` or a host module (`os` / `subprocess` / …) |
| `scope.dspy-code-execution` | py | error | DSPy `ProgramOfThought` / `PythonInterpreter` — LLM output reaches a code interpreter |
| `scope.google-adk-unsafe-code-executor` | py | error | Google ADK `UnsafeLocalCodeExecutor` — runs model-generated code in-process (RCE) |
| `scope.autogen-local-code-executor` | py | error | AutoGen / AG2 `LocalCommandLineCodeExecutor` — runs model-generated code on the host (RCE) |
| `scope.pos.smolagents-code-agent-sandboxed` | py | info | **Positive:** `CodeAgent` runs code in an `e2b` / `docker` / `modal` / `blaxel` sandbox |
| `scope.pos.pydantic-ai-usage-limits-present` | py | info | **Positive:** Pydantic AI run passes `usage_limits=UsageLimits(...)` — budget bounded |
| `scope.pos.adk-max-iterations-present` | py | info | **Positive:** Google ADK `LoopAgent` sets an explicit `max_iterations` |
| `scope.god-agent-tool-count` | py | warning | Many tool registrations in one place — God Agent pattern |
| `scope.rule-of-two-violation` | py | error | Meta Rule of Two violated — one module has all three risky properties |

## Identity & credentials — `rules/identity/`

| Rule | Lang | Severity | Flags |
|---|---|---|---|
| `sign.hardcoded-credential-literal` | py | error | Hardcoded credential in source — survives prompt injection because it's baked in |
| `sign.hardcoded-credential-literal-ts` | ts | error | Hardcoded credential in source — survives prompt injection |
| `sign.db-connection-without-tls` | py | error | DB connection without TLS — data in transit is plaintext |
| `sign.shared-client-ambient-identity` | py | info | Client built at module scope — every tool call shares one ambient identity (Confused Deputy) |
| `sign.env-var-secret-at-module-scope` | py | warning | Env-var secret read at module scope, reused across all tool calls — ambient identity |
| `sign.env-var-secret-at-module-scope-ts` | ts | warning | Env-var secret read at module scope, reused across all requests — ambient identity |
| `sign.tool-without-principal-context` | py | warning | Tool lacks a principal/context/auth parameter — can't do Cedar deny-by-default |
| `sign.openai-agents-instructions-from-untrusted-source` | py | warning | `Agent(instructions=...)` built from a call-site value — untrusted text becomes the system prompt |

## Control flow — `rules/control-flow/`

| Rule | Lang | Severity | Flags |
|---|---|---|---|
| `stop.llm-output-to-control-flow` | py | error | LLM output used directly in control flow — CaMeL violation (untrusted data steers the program) |
| `stop.llm-output-to-dangerous-sink` | py | error | LLM-driven f-string SQL execution — injection sink |
| `stop.tool-dispatcher-without-policy-gate` | py | error | Tool dispatcher invokes by name with no policy gate — injected LLM can call any tool |
| `stop.tool-dispatcher-without-policy-gate-ts` | ts | error | Tool `execute()` handler dispatches with no policy / authorization check |
| `stop.openai-agents-tool-without-policy-gate` | py | error | `@function_tool` dispatches with no policy / authorization check |
| `stop.log-output-with-secrets` | py | error | Log / print interpolates a likely secret — logs become an exfiltration vector |
| `stop.llm-provider-missing-moderation` | py | info | LLM completion with no moderation classifier in the same function — advisory: moderation usually lives at another layer, so this cannot floor |
| `stop.llm-provider-missing-moderation-ts` | ts | info | LLM call with no moderation classifier in the same function — advisory, aligned with the Python variant |

## MCP — `rules/mcp/`

| Rule | Lang | Severity | Flags |
|---|---|---|---|
| `scope.tool-exposes-code-execution` | py | error | LLM tool whose name/description advertises code/shell execution (a `python`/`terminal` tool) — direct LLM-output-to-RCE surface |
| `scope.mcp-server-without-input-validation` | py | error | MCP tool params reach dangerous sinks unvalidated — tool poisoning / RCE |
| `scope.mcp-stdio-spawn-from-external-config` | py | error | MCP stdio spawn recipe (command/args/env) assigned from a caller-supplied config with no server-side origin — attacker-controlled argv |
| `sign.mcp-client-without-server-allowlist` | py | warning | MCP client built from a variable server config with no allowlist in scope — endpoint trust unverified at the call site (advisory; the spawn case has its own rule above) |
| `sign.mcp-tool-without-allowlist` | py | warning | MCP tool lacks URL/path allowlist — SSRF / path traversal |
| `scope.mcp-prompt-injection-in-tool-description` | py | warning | Imperative phrases in a tool description — injection planted in the prompt surface |

## Memory — `rules/memory/`

| Rule | Lang | Severity | Flags |
|---|---|---|---|
| `scope.shared-memory-no-namespace` | py | error | Shared-store write with no per-agent/tenant namespace — Brooks Dropbox poisoning |
| `stop.memory-tainted-read-flows-to-external` | py | error | Memory read flows to an external request — tainted memory may be exfiltrated |
| `sign.memory-write-no-auth-context` | py | warning | Memory write with no authorization check — any tool call can write |
| `scope.rag-without-source-attribution` | py | warning | Retrieved doc content assembled into a prompt string with no provenance field in the assembling scope |

## Skills — `rules/skills/`

| Rule | Lang | Severity | Flags |
|---|---|---|---|
| `sign.skill-bypasses-permission` | py | error | Skill sets `dangerously-skip-permissions` / `bypassPermissions` — disables the deny-by-default gate |
| `scope.skill-with-dangerous-tool-combo` | py | error | Skill grants filesystem + network + shell — Lethal Trifecta candidate |
| `scope.skill-without-description` | py | info | Skill / tool lacks a description — LLM can't reason about when to call it, defaults to over-use |

## Gateway — `rules/gateway/`

| Rule | Lang | Severity | Flags |
|---|---|---|---|
| `sign.a2a-communication-without-auth` | py | error | Agent-to-agent send with no auth header / signature — agent impersonation |
| `sign.gateway-unauthenticated-endpoint` | py | error | Gateway / MCP endpoint with no auth dependency — anyone can invoke tools |
| `stop.direct-tool-bypasses-gateway` | py | error | Tool invoked directly, bypassing the gateway / reference monitor |
| `stop.gateway-without-policy-engine` | py | warning | Gateway endpoint with no policy engine (Cedar / OPA / AWS Verified Permissions) |

## Config surface — `rules/config/`

| Rule | Lang | Severity | Flags |
|---|---|---|---|
| `sign.agent-permission-bypass-config` | json | error | Agent config disables the approval gate (bypassPermissions / dangerously-skip-permissions / YOLO / auto-run-all / sandbox:false) |
| `sign.mcp-server-insecure-transport-config` | json | warning | MCP server configured over plaintext `http://` transport |
| `sign.plaintext-secret-in-config` | json | error | Plaintext credential token committed in an agent / MCP config file |

> Cursor and Claude Code are config surfaces, not app code. ast-grep has no markdown
> parser, so prompt-injection in `.cursorrules` / `*.mdc` / `SKILL.md` is covered by
> `scripts/scan-markdown.sh` (a grep pre-pass), not an ast-grep rule.

## Rules derived from the knowledge base — `kb-*.yml`

These rules were written from raxIT knowledge-base learnings: a Control activity (the `A`/`B`/`C`/`D` ids, from the Control library at kb-api.raxit.ai) and, where one applies, the threat patterns (`PAT-…`) it was learned from. The ids live in each rule's `metadata.kb`. KB-derived rules enter at `info`; severity is raised only after their precision on real scans is measured.

| Rule | Lang | Severity | Flags | Control activities | Patterns |
|---|---|---|---|---|---|
| `scope.pos.kb.sandboxed-code-exec-autogen` | py | info | **Positive:** AutoGen code execution uses DockerCommandLineCodeExecutor, so model-written code runs in a container instead of on the host | B006.3 |  |
| `scope.pos.kb.sandboxed-code-exec-crewai` | py | info | **Positive:** a CrewAI Agent enables code execution and leaves it in the default "safe" mode, which runs model-written code in a Docker sandbox | B006.3 |  |
| `scope.pos.kb.sandboxed-code-exec-google-adk` | py | info | **Positive:** a Google ADK agent uses a contained code executor (ContainerCodeExecutor, VertexAiCodeExecutor or BuiltInCodeExecutor), so model-written code does not run in the application's own process | B006.3 |  |
| `scope.kb.unsandboxed-code-exec-crewai` | py | info | CrewAI Agent enables code execution with code_execution_mode="unsafe", so model-written code runs directly on the host instead of in the Docker sandbox | B006.3 | PAT-51dfb50e3faf, PAT-2a2c998ac88f |
| `scope.kb.unsandboxed-code-exec-langchain` | py | info | LangChain Python REPL or shell tool is constructed | B006.3 | PAT-51dfb50e3faf, PAT-2a2c998ac88f |
| `stop.pos.kb.human-approval-crewai` | py | info | **Positive:** a CrewAI Task sets human_input=True, so a person reviews the agent's result before the task is accepted | D003.4 |  |
| `stop.pos.kb.human-approval-langgraph` | py | info | **Positive:** a LangGraph graph is compiled with interrupt_before or interrupt_after, so execution pauses for a person at the named nodes | D003.4 |  |
| `stop.pos.kb.input-guardrail-openai-agents` | py | info | **Positive:** an OpenAI Agents SDK Agent is constructed with input_guardrails, so a guardrail runs on the agent's input and can stop the run | B002.4, B005.1 |  |
| `stop.pos.kb.output-guardrail-openai-agents` | py | info | **Positive:** an OpenAI Agents SDK Agent is constructed with output_guardrails, so a guardrail runs on the agent's output and can stop the run | C005.3, C007.2 |  |
| `sign.kb.agent-link-without-tls-mcp` | py | info | MCP client connects to a non-local server over plaintext http:// | B008.2 |  |
| `sign.kb.tool-server-without-auth-mcp` | py | info | MCP server is served over an HTTP transport (SSE or streamable HTTP) and the FastMCP server in this file is constructed with no auth setting | B008.1 | PAT-59347abc0007, PAT-81f418da0237 |
