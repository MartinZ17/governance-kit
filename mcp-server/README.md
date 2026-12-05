# MCP server (planned)

A Python [Model Context Protocol](https://modelcontextprotocol.io) server that exposes deterministic tools over the same `knowledge/` YAML the skills use, so results are repeatable and testable:

- `classify_ai_system` — rule-based risk tier from structured facts, no LLM
- `get_obligations(role, risk_level)` — obligations with articles and application dates
- `crosswalk_lookup(requirement)` — EU AI Act ↔ ISO/IEC 42001 ↔ NIST AI RMF
- `export_document` — DOCX/PDF from a template

Planned for after the first skills are released. Distribution via `uvx` / `pip install`.
