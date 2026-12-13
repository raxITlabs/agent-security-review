<h1 align="center">agent-security-review</h1>

<p align="center">
  <a href="https://ast-grep.github.io/">ast-grep</a> rules that catch insecure patterns in AI-agent code before they ship.<br>
  <strong><!-- rules:count -->150 rules · 8 components<!-- /rules:count --> · Python and TypeScript · vendor-neutral</strong>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2a48bf?style=flat-square&labelColor=18120c" alt="MIT license"></a>
  <!-- rules:badge --><a href="docs/RULES.md"><img src="https://img.shields.io/badge/rules-150-2a48bf?style=flat-square&labelColor=18120c" alt="150 rules"></a><!-- /rules:badge -->
  <img src="https://img.shields.io/badge/languages-Python%20%7C%20TypeScript-2a48bf?style=flat-square&labelColor=18120c" alt="Python and TypeScript">
  <a href="https://ast-grep.github.io/"><img src="https://img.shields.io/badge/powered%20by-ast--grep-2a48bf?style=flat-square&labelColor=18120c" alt="powered by ast-grep"></a>
  <a href="#use-it-in-claude-code"><img src="https://img.shields.io/badge/Claude%20Code-plugin-2a48bf?style=flat-square&labelColor=18120c&logo=claude&logoColor=white" alt="Claude Code plugin"></a>
  <a href="https://raxitlabs.com/threat-intel"><img src="https://img.shields.io/badge/threat%20intel-raxitlabs.com-2a48bf?style=flat-square&labelColor=18120c" alt="threat intel at raxitlabs.com"></a>
  <a href="https://github.com/raxITlabs/agent-security-review/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/raxITlabs/agent-security-review/ci.yml?branch=main&style=flat-square&labelColor=18120c&label=CI" alt="CI status"></a>
</p>

## How the rules are made

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/rule-pipeline-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/rule-pipeline-light.svg">
  <img src="docs/images/rule-pipeline-light.svg" width="100%" alt="An automated daily pipeline turns an incident into a threat pattern, links it to AI security controls and generates an ast-grep rule with a bad and a safe example. A person reviews each batch before it merges into this repo. At scan time ast-grep matches the rules against your code with no model involved, so every run gives the same findings.">
</picture>

Our pipeline reads incidents, advisories and papers from NVD, MITRE ATLAS, OWASP and arXiv. It writes each one up as a threat pattern in a fixed grammar: threat source, prerequisite, threat action, threat impact and impacted asset. It links that pattern to the AI security controls that stop it, then generates an ast-grep rule with one bad and one safe example. A sync job pulls new rules once a day and pushes them to a branch. A person opens the pull request and reviews the batch before anything reaches `main`.

The scan has no model in it. ast-grep matches each rule against the syntax tree of your code, so the same code and the same rules give the same findings every time you run it. Each rule records where it came from in `metadata.kb.origin`, one of `hand-written`, `kb-backfill` or `kb-generated`. You can browse the threat patterns behind the rules at [raxitlabs.com/threat-intel](https://raxitlabs.com/threat-intel).

## What it catches

| Component | Catches |
|---|---|
| **agent** | unbounded loops, denial-of-wallet, God-Agent sprawl, Rule-of-Two violations |
| **identity** | hardcoded credentials, plaintext DB connections, ambient identity / Confused Deputy |
| **control-flow** | LLM output reaching sinks or control flow, secrets in logs, ungated tool dispatch |
| **mcp** | tool poisoning, prompt injection in tool descriptions, SSRF, missing allowlists |
| **memory** | shared-store poisoning, tainted-read exfiltration, unauthorized writes |
| **skills** | lethal-trifecta tool combos, permission bypass, missing descriptions |
| **gateway** | unauthenticated endpoints, gateway bypass, missing policy engine |
| **config** | CI agent prompts built from issue or PR text, disabled approval gates, plaintext secrets and http:// MCP transports in config files |

See the [full rule catalog](docs/RULES.md) for every rule, its severity and what it flags.

## Quick start

```bash
brew install ast-grep                              # one-time
ast-grep scan --config sgconfig.yml --no-ignore hidden /path/to/code  # scan a directory, including .github/ and .claude/
ast-grep scan --config sgconfig.yml --no-ignore hidden --json .       # JSON output
```

Run against the bundled test corpus: `./scripts/run-fixtures.sh`

## Use it in Claude Code

Install the scanner as a Claude Code skill, then ask *"security-review my agent code"*. Claude fetches the latest rules, runs the scan and reports findings with fixes.

As a plugin, the recommended route:

```text
/plugin marketplace add raxITlabs/agent-security-review
/plugin install agent-security@raxitlabs
```

Through [skills.sh](https://skills.sh), which works across Claude Code, Cursor, Copilot and 20+ other agents:

```bash
npx skills add raxITlabs/agent-security-review
```

Or as a standalone skill with a one-line install:

```bash
curl -fsSL https://raw.githubusercontent.com/raxITlabs/agent-security-review/main/install.sh | bash
```

Every route pulls the latest rules from this repo at scan time, falls back to a bundled copy when offline, and needs [ast-grep](https://ast-grep.github.io/) (`brew install ast-grep`). Skill source: [`skills/agent-security-review/`](skills/agent-security-review/).

## Docs

- [How it works](docs/how-it-works.md): the Scope/Sign/Stop thesis and a full worked scan of a vulnerable agent
- [Rule catalog](docs/RULES.md): every rule, its severity, and what it flags
- [Frameworks](docs/FRAMEWORKS.md): Scope / Sign / Stop, MAESTRO 7-layer, and source references
- [Contributing](docs/CONTRIBUTING.md): repo layout, rule schema, how to add a rule
- [Release flow](docs/RELEASE.md): how merged rules reach the scanners

## License

[MIT](LICENSE) © raxIT Labs. We run these rules in production and welcome contributions. See [Contributing](docs/CONTRIBUTING.md).
