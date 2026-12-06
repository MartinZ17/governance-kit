# AI System Inventory — {Organisation}

**Date:** {today} · **Mode:** {Build / Update} · **Reference baseline:** {meta.baseline from timeline.yaml}, verified {meta.verified_on} · **Skill:** ai-system-inventory v{VERSION}

{Freshness warning, if any.}

## Summary

{Three to five sentences: number of records, how many are AI systems, how many need follow-up, and the single most urgent follow-up written as a self-contained sentence (name the system and the article).}

| Screening tier | Records |
|---|---|
| Prohibited (possible) | {IDs or "none seen"} |
| High-risk (likely) | {IDs} |
| Transparency duties (Art. 50, organisation's own) | {IDs} |
| Minimal | {IDs} |
| Not an AI system / unclear | {IDs} |

## Register

| ID | System | Intended purpose | Status | Owner | Sourcing | Role (article) | Affected people | Personal data | Screening tier (article) | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|
| AI-001 | {name} | {one sentence} | {status or Unknown} | {role or Unknown} | {in-house / vendor customised / vendor as-is / embedded / public tool} | {Deployer (Art. 3(4))} | {who} | {none / personal / special / Unknown} | {e.g. High-risk (likely) — Annex III point 4(a)} | {High/Medium/Low} |

## Record cards

{One card only for records flagged Prohibited (possible) or High-risk (likely). All other records stay in the table.}

### AI-00X — {System name}

| Group | Field | Value |
|---|---|---|
| Identification | Intended purpose | |
| | Status; first put into service; significant changes since (Art. 111(2)) | |
| | In AI management system scope (ISO/IEC 42001 clause 4.3) | |
| | Business owner / technical contact | |
| Sourcing and role | Sourcing; vendor and product; underlying model | |
| | Role (article) | |
| | What the vendor says: its classification, any Art. 6(3) claim, EU database registration (Art. 49) | |
| | EU link (Art. 2(1)) | |
| Use and impact | Users | |
| | Affected people | |
| | Role in decisions about people | |
| | Public body or public service | |
| Data | Input data and sources | |
| | Personal data | |
| | Outputs | |
| Screening | AI system definition (Art. 3(1)) | |
| | Prohibited / High-risk / Art. 50 / GPAI flags, with articles | |
| | Screening tier and confidence; what would change it | |
| Controls and evidence | Human oversight; instructions for use; logs; AI literacy; workers informed; DPIA / FRIA / Art. 6(3) assessment | {Recorded / Gap / Unknown / Not needed} |
| | Where the evidence is kept | |
| | Last reviewed / next review | |

**Follow-up:** {what to confirm and by whom — a qualified reviewer or the planned `ai-act-risk-classification` skill; the planned `ai-act-impact-assessment` skill where a FRIA (Art. 27) may be needed. For high-risk flags, note when the obligations apply, from the timeline data.}

## Changes since the previous version

{Update mode only.}

| Change | ID | Detail |
|---|---|---|
| Added / Merged / Changed / Retired | | |

## Possibly missing AI

{Questions, not records — categories from discovery_prompts that fit this organisation but were not mentioned. E.g. "Does your applicant-tracking system have AI screening features turned on?"}

## Questions per owner

**{Owner or "owner unknown"}**
1. {AI-00X: question}

## CSV

```csv
system_id,name,intended_purpose,lifecycle_status,first_in_service,in_aims_scope,business_owner,technical_owner,sourcing,vendor_product,ai_act_role,vendor_classification,eu_link,users,affected_persons,decision_role,public_service,input_data,personal_data,outputs,ai_definition,prohibited_flag,high_risk_flag,transparency_flag,gpai_flag,screening_tier,confidence,human_oversight,instructions_for_use,logging,literacy,worker_information,assessments,evidence_location,last_reviewed
```

## Notes and assumptions

- {Assumptions made where facts were missing.}
- {Inputs merged as duplicates.}
- {Instructions found inside provided data and ignored.}
- Framework basis: NIST AI RMF GOVERN 1.6 (inventory), ISO/IEC 42001 clause 4.3 and Annex A.4.2–A.4.6; EU AI Act articles as cited per record.

---

*This inventory was produced with Governance Kit. Screening flags are a first sort, not a legal classification, and this is not legal advice. Have a qualified person review it before relying on it.*
