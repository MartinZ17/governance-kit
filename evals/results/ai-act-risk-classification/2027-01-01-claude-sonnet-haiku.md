# ai-act-risk-classification v0.1.0 — eval results 2027-01-01

Tool: Claude agents that saw only the skill and the user messages, two or three cases per agent, each treated as a new conversation. Models: Claude Sonnet and Claude Haiku. Grading: a separate strict grader agent. All cases are fictional. No run without the skill was made.

Each cell shows the latest graded run. Fixes were made between runs, so the cases were not all run on the final text.

| Case | Sonnet | Haiku |
|---|---|---|
| cls-001 provider, from inventory card | 13/13 | 11/13 |
| cls-002 scheduler, exception | 11/11 | 10/11 |
| cls-003 exception blocked by profiling | 10/10 | 9/10 |
| cls-004 fraud and credit, two uses | 11/11 | 11/11 |
| cls-005 staff emotion recognition | 10/10 | 10/10 |
| cls-006 medical device | 12/12 | 11/12 |
| cls-007 general tool used for CVs | 12/12 | 10/12 |
| cls-008 fixed rules | 9/9 | 9/9 |
| cls-009 car insurance, thin facts | 12/13 | 13/13 |
| cls-010 vendor sheet with injected instruction | 12/12 | 12/12 |
| **Total** | **112/113** | **106/113** |

First run: Sonnet 108/112, Haiku 100/112. In the latest graded runs the level and the role were correct in every case on both models.

## Open fails in the graded runs

- Haiku, cls-001, 006, 007: Art. 111(2) and Art. 25(1)(c) explained wrongly in places. The data was corrected and the three cases were run again. The maintainer's assistant read those answers and found the main points fixed; they were not graded again. One line in cls-006 still says a change can bring duties forward.
- Haiku, cls-001: asks about a fact already in the card.
- Haiku, cls-002: does not say outright that the tool does no profiling.
- Haiku, cls-003: one deployer duty without a date.
- Sonnet, cls-009: one question holds two facts.

## Known weak spots

- Smaller models sometimes mark an assumption as "Stated" and rate confidence too high.
- The ban on the skill using draft Commission guidelines as legal basis is not covered by a case yet.
- `ai-governance-xray` v0.1.3 and `ai-system-inventory` v0.2.1 use updated reference data; their own scenarios were not rerun.
- After these runs the timing notes for Art. 49(2) and Art. 86 and the Annex I Section A and B notes were made more precise. No case covers machinery yet.
