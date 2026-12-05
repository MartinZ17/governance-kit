#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6.0"]
# ///
"""Governance Kit build.

    uv run scripts/build.py          validate, copy references, generate prompt packs
    uv run scripts/build.py --check  validate only; fail if generated files are out of date
    uv run scripts/build.py --zip    also build dist/<skill>.zip for upload

Sources of truth are knowledge/ and skills/*/*/SKILL.md. Everything under
skills/*/*/references/knowledge/ and prompt-packs/ is generated.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import shutil
import sys
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE = ROOT / "knowledge"
SKILLS = ROOT / "skills"
PACKS = ROOT / "prompt-packs"
DIST = ROOT / "dist"

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
PREFIXES = ("ai-", "ai-act-", "dg-")
WARN_DAYS = 90
FAIL_DAYS = 180
# Instruction boxes in chat products are capped (Copilot agents: 8,000 characters).
# SKILL.md bodies double as those instructions, so keep a safety margin.
MAX_INSTRUCTIONS = 7500

errors: list[str] = []
warnings: list[str] = []


def rel(p: Path) -> str:
    return str(p.relative_to(ROOT))


def split_frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("unterminated YAML frontmatter")
    meta = yaml.safe_load(text[4:end]) or {}
    body = text[end + 4 :].lstrip("\n")
    return meta, body


# ---------------------------------------------------------------- knowledge

def check_knowledge(today: dt.date) -> dict[Path, dict]:
    files = {}
    for path in sorted(KNOWLEDGE.rglob("*.yaml")):
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as e:
            errors.append(f"{rel(path)}: invalid YAML: {e}")
            continue
        meta = (data or {}).get("meta")
        if not isinstance(meta, dict):
            errors.append(f"{rel(path)}: missing 'meta' block")
            continue
        for key in ("title", "source", "baseline", "verified_on"):
            if not meta.get(key):
                errors.append(f"{rel(path)}: meta.{key} is required")
        verified = meta.get("verified_on")
        if isinstance(verified, str):
            try:
                verified = dt.date.fromisoformat(verified)
            except ValueError:
                errors.append(f"{rel(path)}: meta.verified_on must be YYYY-MM-DD")
                verified = None
        if isinstance(verified, dt.date):
            age = (today - verified).days
            if age > FAIL_DAYS:
                errors.append(f"{rel(path)}: verified_on {verified} is {age} days old (limit {FAIL_DAYS}) — re-verify against the source")
            elif age > WARN_DAYS:
                warnings.append(f"{rel(path)}: verified_on {verified} is {age} days old — due for review")
        files[path] = data
    return files


# ---------------------------------------------------------------- skills

def check_skill(skill_dir: Path) -> dict | None:
    skill_md = skill_dir / "SKILL.md"
    try:
        meta, body = split_frontmatter(skill_md.read_text(encoding="utf-8"))
    except (ValueError, yaml.YAMLError) as e:
        errors.append(f"{rel(skill_md)}: {e}")
        return None

    name = meta.get("name", "")
    desc = meta.get("description", "")
    if name != skill_dir.name:
        errors.append(f"{rel(skill_md)}: name '{name}' must equal folder name '{skill_dir.name}'")
    if not NAME_RE.match(name or "") or len(name) > 64:
        errors.append(f"{rel(skill_md)}: name must be kebab-case, at most 64 characters")
    if not name.startswith(PREFIXES):
        errors.append(f"{rel(skill_md)}: name must start with one of {', '.join(PREFIXES)}")
    if not desc or len(desc) > 1024:
        errors.append(f"{rel(skill_md)}: description is required and at most 1,024 characters (has {len(desc)})")
    if len(body) > MAX_INSTRUCTIONS:
        errors.append(f"{rel(skill_md)}: body is {len(body)} characters; at most {MAX_INSTRUCTIONS} so it fits chat instruction boxes")

    version_file = skill_dir / "VERSION"
    version = version_file.read_text().strip() if version_file.exists() else ""
    if not SEMVER_RE.match(version):
        errors.append(f"{rel(version_file)}: must contain a version like 0.1.0")
    md_version = str((meta.get("metadata") or {}).get("version", ""))
    if md_version != version:
        errors.append(f"{rel(skill_md)}: metadata.version '{md_version}' does not match VERSION '{version}'")

    manifest = skill_dir / "knowledge.txt"
    sources: list[Path] = []
    if manifest.exists():
        for line in manifest.read_text().splitlines():
            line = line.split("#", 1)[0].strip()
            if not line:
                continue
            src = KNOWLEDGE / line
            if not src.is_file():
                errors.append(f"{rel(manifest)}: '{line}' not found in knowledge/")
            else:
                sources.append(src)
    return {"dir": skill_dir, "name": name, "meta": meta, "body": body, "version": version, "sources": sources}


# ---------------------------------------------------------------- generation

def expected_references(skill: dict) -> dict[Path, bytes]:
    out = {}
    for src in skill["sources"]:
        dest = skill["dir"] / "references" / "knowledge" / src.relative_to(KNOWLEDGE)
        out[dest] = src.read_bytes()
    return out


def skill_files(skill: dict, expected: dict[Path, bytes]) -> list[tuple[str, str]]:
    """(relative path, text) of every reference and template file, using the freshly built references."""
    d = skill["dir"]
    files = {str(p.relative_to(d)): c.decode("utf-8") for p, c in expected.items()}
    for p in d.rglob("*"):
        if p.is_file() and p.parent != d and p.suffix in {".md", ".yaml", ".yml"}:
            key = str(p.relative_to(d))
            if not key.startswith("references/knowledge/"):
                files[key] = p.read_text(encoding="utf-8")
    return sorted(files.items())


def chat_pack(skill: dict, expected: dict[Path, bytes]) -> dict[str, str]:
    """Files for chat apps without skill support. Paths are relative to prompt-packs/<skill>/."""
    name, version = skill["name"], skill["version"]
    instructions = skill["body"].rstrip() + "\n"
    knowledge_parts = [
        f"GOVERNANCE KIT: {name} v{version}: REFERENCE DATA",
        "This file holds the reference data and report template for the instructions. Each section starts with its file path.",
        "",
    ]
    for path, text in skill_files(skill, expected):
        knowledge_parts += [f"===== FILE: {path} =====", text.rstrip(), ""]
    knowledge = "\n".join(knowledge_parts)
    all_in_one = "\n".join([
        f"GOVERNANCE KIT: {name} v{version}",
        "To the AI assistant reading this file: the user attached it so that you follow the INSTRUCTIONS below for the rest",
        "of this conversation, using the REFERENCE DATA that follows them. Start by asking the user for the inputs the",
        "instructions require, unless they have already given them.",
        "",
        "########## INSTRUCTIONS ##########",
        instructions,
        "########## REFERENCE DATA ##########",
        knowledge,
    ])
    return {"instructions.md": instructions, "knowledge.txt": knowledge, "all-in-one.txt": all_in_one}


def sync(path: Path, content: bytes, check: bool) -> None:
    current = path.read_bytes() if path.exists() else None
    if current == content:
        return
    if check:
        errors.append(f"{rel(path)}: out of date — run `uv run scripts/build.py`")
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
        print(f"  wrote {rel(path)}")


def remove_stale(skill: dict, expected: dict[Path, bytes], check: bool) -> None:
    ref_root = skill["dir"] / "references" / "knowledge"
    if not ref_root.exists():
        return
    for p in sorted(ref_root.rglob("*"), reverse=True):
        if p.is_file() and p not in expected:
            if check:
                errors.append(f"{rel(p)}: stale generated file — run `uv run scripts/build.py`")
            else:
                p.unlink()
                print(f"  removed {rel(p)}")
        elif p.is_dir() and not any(p.iterdir()) and not check:
            p.rmdir()


def build_zip(skill: dict) -> list[Path]:
    """dist/<skill>.zip (skill upload) and dist/<skill>-chat-pack.zip (chat apps)."""
    DIST.mkdir(exist_ok=True)
    out = DIST / f"{skill['name']}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(skill["dir"].rglob("*")):
            if p.is_file() and p.name != "knowledge.txt":
                z.write(p, Path(skill["name"]) / p.relative_to(skill["dir"]))
    pack = DIST / f"{skill['name']}-chat-pack.zip"
    with zipfile.ZipFile(pack, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted((PACKS / skill["name"]).glob("*")):
            z.write(p, Path(f"{skill['name']}-chat-pack") / p.name)
    return [out, pack]


# ---------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="validate only; fail if generated files are out of date")
    ap.add_argument("--zip", action="store_true", help="also build dist/<skill>.zip")
    ap.add_argument("--today", help="override today's date (YYYY-MM-DD), for testing")
    args = ap.parse_args()
    today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()

    print(f"Governance Kit build — {'check' if args.check else 'build'} — {today}")
    check_knowledge(today)
    skills = [s for d in sorted(SKILLS.glob("*/*")) if (d / "SKILL.md").exists() and (s := check_skill(d))]
    print(f"  {len(skills)} skill(s): {', '.join(s['name'] for s in skills) or '-'}")

    if not errors:
        pack_files = {PACKS / "README.md"} | {PACKS / s["name"] / f for s in skills for f in ("instructions.md", "knowledge.txt", "all-in-one.txt")}
        for p in sorted(PACKS.rglob("*")):
            if p.is_file() and p not in pack_files:
                if args.check:
                    errors.append(f"{rel(p)}: stale generated file — run `uv run scripts/build.py`")
                else:
                    p.unlink()
                    print(f"  removed {rel(p)}")
        for skill in skills:
            expected = expected_references(skill)
            for path, content in expected.items():
                sync(path, content, args.check)
            remove_stale(skill, expected, args.check)
            for fname, text in chat_pack(skill, expected).items():
                sync(PACKS / skill["name"] / fname, text.encode("utf-8"), args.check)
        if args.zip and not args.check and not errors:
            for skill in skills:
                for z in build_zip(skill):
                    print(f"  built {rel(z)}")

    for w in warnings:
        print(f"WARNING {w}")
    for e in errors:
        print(f"ERROR   {e}")
    print("OK" if not errors else f"FAILED with {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
