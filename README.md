# Governance Kit

**Turn your AI assistant into an AI Governance and Data Governance co-pilot.**

Free and open source. Works in Claude, ChatGPT, Microsoft Copilot and Gemini — free plans included, no coding needed.

## The problem

AI regulation and data management have become board-level topics, but most organisations still can't answer the basic questions. Which of our AI tools fall under the EU AI Act, and are any of them high-risk? Which standards should we follow — ISO/IEC 42001, the NIST AI Risk Management Framework? Who owns our data, how good is it, and which policies do we need?

Getting answers usually means working through long regulations and standards (the EU AI Act alone has 113 articles and 13 annexes), buying an expensive governance platform, or starting from a blank page. And the people who need the answers — compliance officers, data protection officers, data stewards, IT and HR managers — rarely have the time for any of that.

## Who it's for

- **Compliance, legal and DPO teams** who need a fast first view before deeper work
- **AI and data governance leads** building a governance program from scratch
- **Data owners and data stewards** who need policies, definitions and clear responsibilities
- **IT, HR and product managers** who just bought or built an AI tool and need to know what applies
- **Consultants and auditors** who want a consistent, cited starting point for client work
- **People learning AI and data governance**, who want an assistant that guides them through the process step by step and explains the reasoning, with the relevant article cited at each step
- **Small and mid-sized organisations** without a governance budget — inside or outside the EU (the EU AI Act also covers non-EU companies whose AI is used in the EU)

## What you get

Describe your situation in plain words, in the AI assistant you already use. You get a structured first deliverable in minutes: every finding tied to a specific article or clause, with a confidence level, and a clear list of what to do first.

**Available today:** an EU AI Act x-ray of your AI systems, an AI system inventory (your AI register), and a risk classification for a single system.
**Coming next:** impact assessments, AI policies, and a crosswalk to ISO/IEC 42001 and the NIST AI RMF — then data governance skills based on DAMA-DMBOK: program set-up, maturity assessment, data policies, business glossary and data contracts.

> **Not legal advice.** Outputs are drafts for review by a qualified person. See [DISCLAIMER.md](DISCLAIMER.md).

## Skills

| Skill | What it does | Status |
|---|---|---|
| [`ai-governance-xray`](skills/ai-governance/ai-governance-xray/) | A fast first scan of an organisation's AI use: which systems fall under the EU AI Act, their likely risk category, what applies now and later, and the biggest gaps — each finding tied to an article | ✅ Available |
| [`ai-system-inventory`](skills/ai-governance/ai-system-inventory/) | An AI register. It asks for the facts it is missing, then gives one 18-line record per AI system — version, purpose, owners, vendor and country, status, affected people, provider or deployer role, decisions, data, a first EU AI Act level with its article, model card, controls, last review and follow-ups — plus a CSV and an intake form for departments | ✅ Available |
| [`ai-act-risk-classification`](skills/ai-governance/ai-act-risk-classification/) | A reasoned classification of one AI system, ready for review and sign-off. Runs eight tests in order — scope, role, prohibited practice, high-risk product, Annex III use, Art. 6(3) exception, transparency, duties and dates — with the fact, article and confidence for each, and what would change the result | ✅ Available |
| `ai-act-impact-assessment` | FRIA and AI impact assessment through to a finished document | Planned |
| `ai-policy-generator` | AI acceptable use policy, approval of new AI tools, vendor questionnaire | Planned |
| `ai-framework-crosswalk` | EU AI Act ↔ ISO/IEC 42001 ↔ NIST AI RMF | Planned |
| `dg-…` (5 skills) | Data governance: program set-up, maturity assessment, policies, glossary and data contracts, data for AI systems | Later |

## Use it in your AI assistant

First download the files from the latest [**Release**](https://github.com/MartinZ17/governance-kit/releases/latest):

- **`ai-governance-xray.zip`** — the skill, for apps that support skills
- **`ai-governance-xray-chat-pack.zip`** — for any AI chat; unzip it to get `all-in-one.txt`, `instructions.md` and `knowledge.txt`

### Quickest way — any AI chat, any plan (free included)

Works in ChatGPT, Claude, Gemini, Microsoft Copilot and others.

1. Open a **new chat**.
2. Attach **`all-in-one.txt`** from the chat pack.
3. Write: *"Follow the instructions in this file."* — then describe your organisation and the AI tools you use.

You need to attach the file again in each new chat. For a reusable setup, use one of the options below.

### Claude (Free, Pro, Max, Team, Enterprise)

1. In Claude, open **Settings → Capabilities** and turn on **Artifacts** and **Create and edit files** (skills need both).
2. Open **Plugins → Skills**, click **Add → Upload plugin**, and upload **`ai-governance-xray.zip`**.
3. In any chat, ask for it: *"Run an AI governance x-ray. We are…"* — Claude loads the skill automatically. Or type /ai-governance-xray.

### Gemini (free) — as a Gem

1. On [gemini.google.com](https://gemini.google.com), open **Explore Gems → New Gem**.
2. Name it *AI Governance X-ray*, and paste the content of **`instructions.md`** into the instructions.
3. Under **Knowledge**, upload **`knowledge.txt`**. Save.

### Microsoft 365 Copilot — as an agent (requires a Copilot licence)

1. In Microsoft 365 Copilot, choose **New agent → Skip to configure**.
2. Name it *AI Governance X-ray* and paste **`instructions.md`** into **Instructions** (it fits the 8,000-character limit).
3. Under **Knowledge**, upload **`knowledge.txt`**. Create the agent.

### ChatGPT Business, Enterprise or Edu — as a skill

In the sidebar open **Plugins → Skills → Add → Upload from your computer** and upload **`ai-governance-xray.zip`**. On personal plans (Free, Go, Plus, Pro), use the *quickest way* above, or a ChatGPT Project with `instructions.md` as its instructions and `knowledge.txt` as a file, where Projects are available.

### Try it

> Run an AI governance x-ray. We are a 400-person parcel delivery company in the EU. We use a chatbot for parcel-tracking questions, an AI tool that screens CVs, Microsoft Copilot for office staff, and an in-house app that assigns routes and shifts to couriers and scores their performance.

You get a report listing each AI system with its likely EU AI Act category, a confidence level and the article it rests on; the obligations that already apply and those that apply later; the top gaps; and next steps. If something essential is missing, the assistant asks first.

## Your privacy

**Governance Kit collects no information about you.** It is a set of text files: it has no server, account, analytics or tracking, and we never see your prompts, documents or reports unless you choose to send them, for example in a bug report.

What you type goes to the AI assistant you choose (Claude, ChatGPT, Copilot, Gemini or another), under that provider's terms and your organisation's rules. Do not paste personal or confidential data unless you are allowed to. GitHub, which hosts the files, and third-party installers such as `npx skills` have their own privacy policies.

The test cases in [`evals/`](evals/) are invented. They describe no real organisation and contain no customer or user data.

## Keeping it current

Regulations change. Every reference file records its source and a `verified_on` date, and changes are tracked through a monthly check, a quarterly review and the [**Regulation changed**](https://github.com/MartinZ17/governance-kit/issues/new?template=regulation-changed.yml) issue form — if you notice something has changed, please report it. Download the latest release to stay up to date.

Current baseline: **Regulation (EU) 2024/1689 (EU AI Act) as amended by Regulation (EU) 2026/1744 (Digital Omnibus on AI), verified 2026-12-05.**

## For developers

Agent Skills tools (Claude Code, GitHub Copilot in VS Code, OpenAI Codex, Cursor and others):

```bash
npx skills add MartinZ17/governance-kit
```

Or copy a skill folder into `.claude/skills/` (Claude Code), `.github/skills/` (Copilot) or `.agents/skills/` (Codex).

How the repository is built:

```
knowledge/     single source of truth — frameworks, obligations and dates as YAML, each with source and verified_on
skills/        SKILL.md workflows (Agent Skills standard); references/ is filled from knowledge/ at build time
evals/         test scenarios with expected outcomes
prompt-packs/  generated chat packs
scripts/       Python build: validate, copy references, generate chat packs and ZIPs
```

```bash
uv run scripts/build.py          # validate, copy references, generate chat packs
uv run scripts/build.py --check  # validate only (CI)
uv run scripts/build.py --zip    # also build dist/*.zip
```

Pushing a tag such as `v0.1.1` publishes a release with the ZIPs automatically.

## Contributing

Contributions are welcome — corrections, eval scenarios, new skills. Read [CONTRIBUTING.md](CONTRIBUTING.md). Commits must be signed off under the [Developer Certificate of Origin](https://developercertificate.org) (`git commit -s`).

## License

[Apache License 2.0](LICENSE). See [NOTICE](NOTICE).

## Need help?

I can help you apply AI and data governance in practice. Email me: martinzdravkov17@gmail.com
