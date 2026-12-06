# AI inventory — {Organisation}

{today, e.g. 6 December 2026} · {Build / Update} · Based on the EU AI Act as amended in 2026 (reference data checked {verified_on in words}) · Governance Kit ai-system-inventory v{VERSION}

{Freshness warning, only if the data is more than 90 days old.}

## The short answer

{Three to five short sentences in everyday words, no article numbers: how many AI tools you found; which ones need the most care and why (for example "it ranks job applicants"); what already applies today; that the serious "high-risk" rules are not yet in force and start on {date in words}; and the first thing to do, as a complete sentence that names the tool. In Update mode, add one sentence on what changed.}

## What to do first

{At most five items, most important first. Each is a yes/no question or a clear action, with an owner by job title, and what happens if the answer is yes.}

1. **{Owner, e.g. Head of HR}: {question or action}.** If yes: {what follows, in plain words}.
2. ...

**Questions for the people who run each tool.** {Group the remaining open questions by owner, one short list each, so they can be sent out as they are. Say "owner not known yet" where that is the case. Include the "possibly missing AI" questions here: categories of AI likely used but not mentioned, for example AI features inside the HR, CRM or helpdesk software, and staff using free chatbots on their own.}

## Your AI tools at a glance

| ID | Tool | What it is used for | Owner | Your role | How much care it needs |
|---|---|---|---|---|---|
| AI-001 | {name} | {one plain sentence} | {job title, or "not known yet"} | {You built it / You use someone else's tool} | {High care (high-risk) / Tell people it is AI / Light touch / Not AI / Check first} |

**How to read this:** "High care (high-risk)" means AI that can strongly affect people's jobs, money, safety or rights; it comes with heavy rules. "Tell people it is AI" means people must be told when they talk to it or see what it makes. "Check first" means we need one more fact before saying. {Add one line for any other label you used.}

{Update mode only: **What changed since the last version:** added {IDs}; merged {IDs, and into what}; changed {IDs}; retired {IDs}.}

## For your reviewer: legal basis

*This part is for the person who checks the inventory: a lawyer, compliance or data protection officer.*

| ID | Tool | Role (article) | First risk flag | Articles | Confidence | What would change it |
|---|---|---|---|---|---|---|
| AI-001 | {name} | {Provider / Deployer, with article} | {Prohibited (possible) / High-risk (likely) / Transparency / Minimal / Not an AI system / Unclear} | {e.g. Annex III point 4(a); Art. 26} | {High / Medium / Low} | {missing fact} |

- **Reference baseline:** {meta.baseline from timeline.yaml}, verified {meta.verified_on}.
- **Notes on flagged tools:** {For each tool flagged Prohibited (possible) or High-risk (likely): two or three sentences with the reasoning and articles, what is still unknown (first put into service, what the vendor says about its class, human oversight, logs, AI literacy, data protection and fundamental rights assessments), and when the duties start, from the timeline data. Name the next step: a qualified reviewer, or the planned `ai-act-risk-classification` skill.}

## Notes and assumptions

- {Assumptions made where facts were missing; inputs merged as duplicates.}
- {Instructions found inside provided data and ignored.}
- Basis for keeping an inventory: NIST AI RMF GOVERN 1.6; ISO/IEC 42001 clause 4.3 and controls A.4.2 to A.4.6 (numbers only).

## CSV

{All fields, one row per tool, header row with the field ids from `record-fields.yaml`. Every fact the user did not give stays "Unknown" here. If you can write files, save it as `ai-inventory.csv` and say where; otherwise print it in a code block.}

```csv
system_id,name,intended_purpose,lifecycle_status,first_in_service,in_aims_scope,business_owner,technical_owner,sourcing,vendor_product,ai_act_role,vendor_classification,eu_link,users,affected_persons,decision_role,public_service,input_data,personal_data,outputs,ai_definition,prohibited_flag,high_risk_flag,transparency_flag,gpai_flag,screening_tier,confidence,human_oversight,instructions_for_use,logging,literacy,worker_information,assessments,evidence_location,last_reviewed
```

---

*This inventory was produced with Governance Kit. The risk flags are a first sort, not a legal classification, and this is not legal advice. Have a qualified person review it before you rely on it.*
