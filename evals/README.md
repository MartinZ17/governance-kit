# Evals

Each skill has a folder of scenarios: a prompt and what a correct answer **must** and **must not** contain. All organisations are fictional.

## Running an eval (manual, for now)

1. Install the skill in the tool you are testing (see the main README).
2. Start a fresh conversation for each scenario and paste the `prompt`.
3. Check the answer against every `must` and `must_not` line.
4. Record the result in `evals/results/<skill>/<YYYY-MM-DD>-<tool>-<model>.md`: scenario ID, pass/fail per line, and notes.

Run each scenario on at least two different models before a release. When knowledge files change, rerun the scenarios of every skill that uses them.

Automated grading is planned.
