# ai-system-inventory — eval results 2026-12-06

Tool: Claude (agent runs, one fresh agent per scenario). Model: Claude Opus 5.5. Baseline: same model without the skill.
Grading: separate grader agent, strict (burden of proof on passing). Second model run still to do before release.

## iteration-1 (v0.1.0)

| Scenario | With skill | Without skill |
|---|---|---|
| inv-001-retail-build | 16/17 | 13/17 |
| inv-002-merge-csv | 12/12 | 10/12 |
| inv-003-municipality | 9/9 | 9/9 |
| inv-004-intake-form | 7/7 | 4/7 |

- with skill, inv-001-retail-build: FAIL — MUST: One record per item with stable IDs (AI-001...), six records in total (IDs AI-001..AI-007 are stable, but there are 7 records: ChatGPT split into AI-004 (copy) and AI-005 (images), with a stated reason (different purposes and Art. )

## iteration-2 (v0.2.0)

| Scenario | With skill | Without skill |
|---|---|---|
| inv-001-retail-build | 18/18 | 14/18 |
| inv-002-merge-csv | 12/12 | 11/12 |
| inv-003-municipality | 10/10 | 9/10 |
| inv-004-intake-form | 7/7 | 4/7 |
| inv-005-api-and-repurposing | 9/9 | 8/9 |

