# Prompt packs

Single-file versions of each skill, for AI tools that do not support Agent Skills:

- **Custom GPT** — paste the file into the GPT's instructions, or upload it as knowledge and point the instructions to it.
- **Microsoft 365 Copilot / Copilot Studio agent** — use the file as the agent's instructions or knowledge source.
- **Claude Project** — add the file to the project knowledge and ask Claude to follow it.

Each file contains the skill's instructions plus its reference data and templates. The files are **generated** by `scripts/build.py` from `skills/` and `knowledge/` — do not edit them by hand.
