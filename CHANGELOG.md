# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org).

## [Unreleased]

## [0.1.3] — 2027-01-01

### Added
- `ai-act-risk-classification` skill (v0.1.0): classifies one AI system for one use in eight ordered tests and writes a decision for review and sign-off, with the strongest counter-argument, what would change the result, duties for the role, missing facts and a line for the inventory. Takes a card from `ai-system-inventory`.
- `knowledge/eu-ai-act/classification.yaml`: tests, results, Art. 6(1a)-(1c), the Art. 6(3) exception with Art. 6(4) and 49(2), common mistakes, vendor evidence and review triggers. Verified 2027-01-01.
- Eval scenarios for `ai-act-risk-classification` (11).
- `ai-system-inventory` v0.2.0: asks for missing facts in one message (at most 8 questions, "don't know" and "go ahead" accepted) before it writes the report.
- Short record: 18 lines for every AI system, shown as one card per system in the report. The full record opens only for systems flagged prohibited, high-risk or unclear, or on request.
- New inventory fields: version, vendor country, sold to, approval status, data leaving the EU, vendor training on data, countries of affected people, model card, controls summary, open follow-ups; status "development".
- `record-fields.yaml`: questions per field, question priority, places to look for unreported AI, and refresh triggers.
- Eval scenarios inv-006 (insurer, ten systems), inv-007 (start-up provider) and inv-008 (hidden high-risk use); two-turn testing with `reply` and `must_first`.
- README and DISCLAIMER: Governance Kit collects no user data; eval cases are fictional.

### Changed
- `prohibited-practices.yaml`: the prohibitions added in 2026 are now cited as Art. 5(1)(ba) and (bb), with the scope rules of Art. 5(1a).
- `annex-iii.yaml` and `record-fields.yaml`: registration of systems using the Art. 6(3) exception was kept, not dropped (Art. 49(2)); Art. 6(1a)-(1c) noted.
- `obligations.yaml`: Art. 26(11), 27 and 86 marked as Annex III only; Art. 26(7) limited to workers who are subject to the system.
- Timing of Art. 49(2) and Art. 86, and the limited set of articles for Annex I Section B products (including machinery), written out in the reference data.
- `ai-governance-xray` v0.1.3 and `ai-system-inventory` v0.2.1: updated reference data and links to the new skill.
- Inventory report: "May be banned" and "data risk now" labels; long question lists per owner replaced by the questions asked up front and up to three follow-ups per system.

## [0.1.2] — 2026-12-06

### Added
- `ai-system-inventory` skill (v0.1.0): builds, cleans up and merges an AI register — one standard record per AI system (purpose, owner, sourcing, provider or deployer role, affected people, data, first EU AI Act screening flag with article and confidence, controls and evidence), questions per owner, a "possibly missing AI" check, a CSV, and an intake questionnaire for system owners. Three modes: Build, Update/merge, Intake form.
- `knowledge/ai-inventory/record-fields.yaml`: the inventory fields, why each is collected (EU AI Act articles, NIST AI RMF GOVERN 1.6, ISO/IEC 42001 clause and control numbers), control status values and discovery prompts for commonly missed AI. Verified 2026-12-06.
- Eval scenarios for `ai-system-inventory` (5): retail build, messy CSV merge with prompt injection, municipality, intake form, API-built chatbot and repurposed general-purpose AI.

### Changed
- Plain-language output for both skills (`ai-governance-xray` v0.1.2, `ai-system-inventory` v0.1.0), written for a manager with no legal or AI background:
  - Two layers: a plain top (short answer, at most five actions with an owner and yes/no questions, a five-column at-a-glance table) and a "For your reviewer: legal basis" section that keeps every article, annex point, confidence level and "what would change it".
  - Terms explained in brackets on first use (provider, deployer, high-risk, deep fake); no article numbers or internal labels (lens, tier, baseline, GPAI, SME) in the plain layer, tables included.
  - Dates in words; the report says once that high-risk duties are not yet in force, and explains any second date (e.g. 2 August 2030 for systems already used by public authorities) with the system it covers.
  - Fines given in euros and as a share of turnover for the company's size; an assumed turnover is labelled as assumed.
  - Inventory: no rows of "Unknown" in the report (the CSV keeps them); each missing fact becomes a question to its owner; worker-scoring systems get the workers'-representatives question (Art. 26(7)).
  - Intake questionnaire intro rewritten in plain words.
- Tested on four scenarios (xray-001, xray-003, inv-001, inv-003) with a novice-reader review (average clarity 2.25 → 3.5 out of 5) and an expert substance check (all must-items met; articles, dates and fine caps unchanged).
- `knowledge/eu-ai-act/annex-iii.yaml`: use cases carry their Annex III letters, so findings can cite e.g. "Annex III point 4(a)".
- `knowledge/eu-ai-act/obligations.yaml`: Annex III point 2 (critical infrastructure) is excluded from the FRIA (Art. 27(1)) and registered at national level (Art. 49(5)); Art. 49(3) cited for public-authority registration.
- `ai-governance-xray` v0.1.2, after review of the Northwind (xray-001) output:
  - Asks for headcount and turnover, and names SME or small mid-cap relief instead of assuming large-company rules.
  - Cites Art. 3(3), not Art. 25, for in-house systems; Art. 25 is kept for third-party systems.
  - Names the conformity route for high-risk systems the organisation provides (Art. 43).
  - Flags related EU law by name (GDPR, Platform Work Directive, national labour law).
  - Output is the report only, with no process narration, and the most urgent action is a self-contained sentence.
- `knowledge/eu-ai-act/`: small mid-cap definition and relief (`scope-and-roles.yaml`), Art. 99(6a) fine caps (`penalties.yaml`), the Art. 43(2) internal-control route and related EU law (`obligations.yaml`). Verified 2026-12-06.
- Eval xray-001: new must and must-not lines for enterprise size, conformity route, the Art. 25 citation and process narration.

## [0.1.1] — 2026-12-05

### Changed
- `ai-governance-xray` v0.1.1: instructions shortened to fit 8,000-character instruction boxes in chat products (e.g. Microsoft 365 Copilot agents); same lenses, gap hunter and output rules.
- Prompt packs replaced by chat packs per skill: `instructions.md` (paste into an agent or Gem), `knowledge.txt` (upload as knowledge) and `all-in-one.txt` (upload into any AI chat).
- README rewritten around chat apps, including free plans.

### Added
- Build check that every SKILL.md body is at most 7,500 characters.
- Release workflow: pushing a `v*` tag publishes a GitHub release with the skill ZIP and chat-pack ZIP.

## [0.1.0] — 2026-12-05

### Added
- Repository skeleton: license (Apache-2.0), NOTICE, disclaimer, contribution guide with DCO, code of conduct, security policy, issue templates.
- `knowledge/eu-ai-act/` — risk tiers, prohibited practices, Annex III areas, transparency duties, obligations by role, penalties and application timeline. Baseline: Regulation (EU) 2024/1689 as amended by Regulation (EU) 2026/1744, verified 2026-12-05.
- `ai-governance-xray` skill (v0.1.0) — fast first scan of an organisation's AI use against the EU AI Act.
- Python build script: validation, staleness check on `verified_on` dates, reference copying, prompt-pack generation, ZIP packaging.
- Eval scenarios for `ai-governance-xray`.
