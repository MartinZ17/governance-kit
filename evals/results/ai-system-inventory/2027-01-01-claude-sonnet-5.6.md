# ai-system-inventory v0.2.0 — eval results 2027-01-01

Tool: Claude, one fresh agent per scenario, with access to the skill and the user messages only. Model under test: Claude Sonnet. Grading: a separate strict grader agent. All cases are fictional. No run without the skill was made this time.

Two-turn runs: the agent saved its first answer before it could read the user's reply.

## Results

Each row shows the latest run. Fixes were made between runs, so the scenarios were not all run on the final text.

| Scenario | Run 1 | Run 2 | Run 3 | Latest |
|---|---|---|---|---|
| inv-001-retail-build | 18/18 | – | – | 18/18 |
| inv-002-merge-csv | 12/12 | – | – | 12/12 |
| inv-003-municipality | 10/10 | 10/10 | – | 10/10 |
| inv-004-intake-form | 7/7 | – | – | 7/7 |
| inv-005-api-and-repurposing | 7/9 | 7/9 | 8/9 | 8/9 |
| inv-006-insurer-ten-systems | 13/14 | 13/14 | – | 13/14 |
| inv-007-startup-provider | 12/13 | 13/13 | – | 13/13 |
| inv-008-hidden-high-risk | 5/5 | 5/5 | – | 5/5 |
| **Total** | **84/88** | | | **86/88** |

## Open fails

- inv-005: the unknown date of first use is listed as "still to find out" but not turned into a question for a named person.
- inv-006: one question asked for vendor and country together. The skill now allows that pair; the scenario was not rerun after that change.

## Fixed between runs

- Questions bundled several facts into one number (12 to 20 question marks in 8 questions).
- Facts already given were asked again.
- Art. 50(2) was assigned to the provider of an app on a third-party model without a reason.
- Customers of a provider were called deployers without citing Art. 3(4).
- Unknown owners did not always become a follow-up; health data was not always marked as special category (GDPR Art. 9).

## Known weak spots

- The CSV can say less than the cards, for example by dropping "(assumed)".
- Confidence is sometimes High where a fact was assumed.
- Art. 26(7) (informing workers) was cited for job applicants, where Art. 26(11) fits.
