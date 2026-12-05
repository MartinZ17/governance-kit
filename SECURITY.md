# Security Policy

## Reporting a vulnerability

Please **do not** open a public issue for security problems. Report them privately via [GitHub private vulnerability reporting](https://github.com/MartinZ17/governance-kit/security/advisories/new) or by email to **martinzdravkov17@gmail.com**.

Include what you found, how to reproduce it, and the potential impact. You will get an acknowledgement within 7 days.

## What counts as a security issue here

Governance Kit is mostly instructions for AI agents, so the main risks are about how an agent behaves when it uses a skill:

- **Prompt injection** — content a user provides (a policy document, an inventory export, a vendor's documentation) that makes the agent ignore the skill's instructions, leak information, or produce a misleading assessment.
- **Unsafe actions** — a skill or script that runs commands, fetches URLs or writes files in ways a user would not expect.
- **Supply chain** — anything in the build scripts or workflows that could let an attacker alter published skills or prompt packs.

Incorrect legal content (a wrong date or article) is not a security issue — please use the **Regulation changed** or bug report issue templates for those.

## Supported versions

Only the latest release receives fixes while the project is in `0.x`.
