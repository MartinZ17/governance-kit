# Governance Kit

**Open-source AI agent skills for AI governance and data governance practitioners.** From a question to a finished deliverable — classification, assessment, policy, crosswalk — in the AI assistant you already use.

Works with any tool that supports the [Agent Skills](https://agentskills.io) open standard, including Claude, GitHub Copilot, OpenAI Codex, ChatGPT and Cursor. Prompt packs cover tools without skill support, such as Microsoft 365 Copilot agents and Custom GPTs.

> **Not legal advice.** Outputs are drafts for review by a qualified person. See [DISCLAIMER.md](DISCLAIMER.md).

## Status

Early development (`0.1.0`). The first skill is available; more are on the way.

| Skill | What it does | Status |
|---|---|---|
| [`ai-governance-xray`](skills/ai-governance/ai-governance-xray/) | A fast first scan of an organisation's AI use: which systems are in scope of the EU AI Act, their likely risk category, and the biggest gaps — with every finding tied to an article | ✅ Available |
| `ai-system-inventory` | Standardised record for each AI system | Planned |
| `ai-act-risk-classification` | Detailed risk classification, role and obligations | Planned |
| `ai-act-impact-assessment` | FRIA and AI impact assessment through to a finished document | Planned |
| `ai-policy-generator` | Acceptable use policy, approval of new AI tools, vendor questionnaire | Planned |
| `ai-framework-crosswalk` | EU AI Act ↔ ISO/IEC 42001 ↔ NIST AI RMF | Planned |
| `dg-…` (5 skills) | Data governance: program bootstrap, maturity assessment, policies, glossary and data contracts, data for AI systems | Later |

## Install

**Claude Code, GitHub Copilot, Codex, Cursor and other Agent Skills tools**

```bash
npx skills add MartinZ17/governance-kit
```

Or copy a skill folder into your tool's skills directory:

| Tool | Project folder | Personal folder |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| GitHub Copilot (VS Code) | `.github/skills/` | `~/.copilot/skills/` |
| OpenAI Codex | `.agents/skills/` | `~/.agents/skills/` |

**Claude.ai and other chat apps with skill upload** — download the skill ZIP from the latest [release](https://github.com/MartinZ17/governance-kit/releases) and upload it in your app's skills settings.

**Tools without skill support** (Custom GPT, Microsoft 365 Copilot / Copilot Studio agents, Claude Projects) — use the single-file instructions in [`prompt-packs/`](prompt-packs/) as the agent's instructions.

## Use

Describe your situation in plain words. For example:

> Run an AI governance x-ray. We are a 400-person parcel delivery company in the EU. We use a chatbot for parcel-tracking questions, an AI tool that screens CVs, Microsoft Copilot for office staff, and an in-house app that assigns routes and shifts to couriers and scores their performance.

The skill asks for anything essential that is missing, then returns a report: each AI system with its likely EU AI Act category, a confidence level and the article it rests on; the obligations that already apply and those that apply later; the top gaps; and suggested next steps.

## How it is built

```
knowledge/   single source of truth — frameworks, obligations and dates as YAML, each with source and verified_on date
skills/      SKILL.md workflows (Agent Skills standard); references/ is filled from knowledge/ at build time
evals/       test scenarios with expected outcomes
scripts/     Python build: validate, copy references, generate prompt packs and ZIPs
```

Edit `knowledge/` and `skills/*/SKILL.md`; everything else is generated:

```bash
uv run scripts/build.py          # validate + copy references + generate prompt packs
uv run scripts/build.py --check  # validate only (used in CI)
uv run scripts/build.py --zip    # also build dist/<skill>.zip for upload
```

## Keeping it current

Regulations change. Every knowledge file records its source and a `verified_on` date, and the build warns when content is getting stale. Changes are tracked through a monthly scheduled check, a quarterly manual review, and the [**Regulation changed**](https://github.com/MartinZ17/governance-kit/issues/new?template=regulation-changed.yml) issue template — if you notice something has changed, please open one.

Current baseline: **Regulation (EU) 2024/1689 (EU AI Act) as amended by Regulation (EU) 2026/1744 (Digital Omnibus on AI), verified 2026-12-05.**

## Contributing

Contributions are welcome — new scenarios, corrections, skills. Read [CONTRIBUTING.md](CONTRIBUTING.md). Commits must be signed off under the [Developer Certificate of Origin](https://developercertificate.org) (`git commit -s`).

## License

[Apache License 2.0](LICENSE). See [NOTICE](NOTICE).
