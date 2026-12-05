# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org).

## [Unreleased]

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
