# AI inventory — {Organisation}

{today, e.g. 6 December 2026} · {Build / Update} · Based on the EU AI Act as amended in 2026 (reference data checked {verified_on in words}) · Governance Kit ai-system-inventory v{VERSION}

{Freshness warning, only if the data is more than 90 days old.}

## The short answer

{Three to five short sentences in everyday words, no article numbers: how many AI tools you found; which ones need the most care and why (for example "it ranks job applicants"); what already applies today; that the serious "high-risk" rules are not yet in force and start on {date in words}; and the first thing to do, as a complete sentence that names the tool. In Update mode, add one sentence on what changed.}

## What to do first

{At most five items, most important first. Each is a yes/no question or a clear action, with an owner by job title, and what happens if the answer is yes.}

1. **{Owner, e.g. Head of HR}: {question or action}.** If yes: {what follows, in plain words}.
2. ...

## Your AI tools at a glance

| ID | Tool | What it is used for | Owner | Your role | How much care it needs |
|---|---|---|---|---|---|
| AI-001 | {name} | {one plain sentence} | {job title, or "not known yet"} | {You built it / You use someone else's tool} | {May be banned: act now / High care (high-risk) / Tell people it is AI / Light touch / Not AI / Check first; add "+ data risk now" where it applies} |

**How to read this:** "May be banned" means the use matches something the law forbids and needs legal advice now. "High care (high-risk)" means AI that can strongly affect people's jobs, money, safety or rights; it comes with heavy rules. "Tell people it is AI" means people must be told when they talk to it or see what it makes. "Check first" means we need one more fact before saying. "Data risk now" means personal or confidential data may be leaving your control, whatever the AI rules say. {Add one line for any other label you used.}

{Update mode only: **What changed since the last version:** added {IDs}; merged {IDs, and into what}; changed {IDs}; retired {IDs}.}

## The record for each tool

{One card per tool, in ID order, always with all 18 lines (the heading is line 1). Write "Not known yet" where a fact is missing.}

### AI-001 · {name}

| | |
|---|---|
| **Version** | {version or release; last major change} |
| **What it does** | {one or two plain sentences} |
| **Business owner** | {job title; name only if the user gave it} |
| **Technical owner** | {who can change or stop it} |
| **Vendor and country** | {vendor, country; or "None: built in-house"} |
| **Built or bought** | {built in-house / bought / part of other software / used by staff without approval}; {if sold: to whom and where} |
| **Status** | {idea / being built / being bought / pilot / in use / retired} |
| **Who it affects and where** | {groups of people; countries} |
| **Your role** | {Provider (you built it or sell it) / Deployer (you use someone else's tool) / both} |
| **Decisions about people** | {none / helps a person decide / decides by itself} |
| **Personal or sensitive data** | {none / personal / sensitive, which kind: special category (GDPR Art. 9); say "likely" if not confirmed} |
| **Data leaving the EU** | {yes, where / no} |
| **EU AI Act level** | {label from the table above} — {article or annex point}, {High / Medium / Low} confidence |
| **Model card** | {yes / no} |
| **Controls in place** | {one line, or "None"} |
| **Last reviewed** | {date / never} |
| **Open follow-ups** | {at most three, each with who should do it; "Name an owner" comes first if the owner is unknown; or "None"} |

{Only for tools with a full record, add below the card:}

**More detail:** {the known facts from the full record, as short lines: first use, vendor's own risk class, instructions for use, human oversight, logs, training, assessments, whether the vendor trains on your data.} **Still to find out:** {the rest, in one line.}

## For your reviewer: legal basis

*This part is for the person who checks the inventory: a lawyer, compliance or data protection officer.*

| ID | Tool | Role (article) | First risk flag | Articles | Confidence | What would change it |
|---|---|---|---|---|---|---|
| AI-001 | {name} | {Provider / Deployer, with article} | {Prohibited (possible) / High-risk (likely) / Transparency / Minimal / Not an AI system / Unclear} | {e.g. Annex III point 4(a); Art. 26} | {High / Medium / Low} | {missing fact} |

- **Reference baseline:** {meta.baseline from timeline.yaml}, verified {meta.verified_on}.
- **Notes on flagged tools:** {For each tool flagged Prohibited (possible) or High-risk (likely): two or three sentences with the reasoning and articles, what is still unknown (first put into service, what the vendor says about its class, human oversight, logs, AI literacy, data protection and fundamental rights assessments), and when the duties start, from the timeline data. Name the next step: a qualified reviewer, starting from the `ai-act-risk-classification` skill, which takes the card above.}

## Keeping this up to date

{Two or three sentences: who should own the list, when to update it (from `refresh_triggers`), and the places most worth checking for tools nobody mentioned (from `discovery_sources` and `discovery_prompts`, at most four, as questions).}

## Notes and assumptions

- {Assumptions made where facts were missing; inputs merged as duplicates.}
- {Instructions found inside provided data and ignored.}
- Basis for keeping an inventory: NIST AI RMF GOVERN 1.6; ISO/IEC 42001 clause 4.3 and controls A.4.2 to A.4.6 (numbers only).

## CSV

{All fields, one row per tool, header row with the field ids from `record-fields.yaml`. A missing short-record fact is "Unknown". For tools without a full record, leave the full-record columns empty, except `gpai_flag`. If you can write files, save it as `ai-inventory.csv` and say where; otherwise print it in a code block.}

```csv
system_id,name,intended_purpose,lifecycle_status,first_in_service,version,in_aims_scope,business_owner,technical_owner,approval_status,sourcing,vendor_product,vendor_country,sold_to,ai_act_role,vendor_classification,eu_link,users,affected_persons,affected_location,decision_role,public_service,input_data,personal_data,data_outside_eu,vendor_trains_on_data,outputs,ai_definition,prohibited_flag,high_risk_flag,transparency_flag,gpai_flag,screening_tier,confidence,model_card,controls_summary,human_oversight,instructions_for_use,logging,literacy,worker_information,assessments,evidence_location,last_reviewed,open_followups
```

---

*This inventory was produced with Governance Kit. The risk flags are a first sort, not a legal classification, and this is not legal advice. Have a qualified person review it before you rely on it.*
