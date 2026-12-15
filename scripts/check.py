#!/usr/bin/env python3
"""Repo check for the toolkit: run locally or in CI. Exits 1 on any problem.

- every skill has valid frontmatter (name matches folder, description present and short)
- the plugin marketplace lists every skill and nothing that doesn't exist
- skill text uses skill-relative paths, so skills also work when installed as a plugin
- every ${CLAUDE_SKILL_DIR}/... path a skill mentions exists
- JSON config files parse
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, ".claude", "skills")
problems = []

def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fields[k.strip()] = v.strip()
    return fields

skills = sorted(d for d in os.listdir(SKILLS) if os.path.isdir(os.path.join(SKILLS, d)))
for name in skills:
    path = os.path.join(SKILLS, name, "SKILL.md")
    if not os.path.isfile(path):
        problems.append(f"{name}: missing SKILL.md")
        continue
    text = open(path, encoding="utf-8").read()
    fm = frontmatter(text)
    if fm is None:
        problems.append(f"{name}: no frontmatter")
        continue
    if fm.get("name") != name:
        problems.append(f"{name}: frontmatter name is {fm.get('name')!r}")
    desc = fm.get("description", "")
    if not desc:
        problems.append(f"{name}: empty description")
    elif len(desc) > 300:
        problems.append(f"{name}: description is {len(desc)} chars (keep it under 300, it loads every session)")
    if len(text.splitlines()) > 500:
        problems.append(f"{name}: SKILL.md over 500 lines; move detail into reference files")

for dirpath, _, files in os.walk(SKILLS):
    if "/threejs-ref/topics" in dirpath:
        continue
    skill = os.path.relpath(dirpath, SKILLS).split(os.sep)[0]
    for f in files:
        if not f.endswith(".md"):
            continue
        p = os.path.join(dirpath, f)
        text = open(p, encoding="utf-8").read()
        rel = os.path.relpath(p, ROOT)
        for m in re.finditer(r"\.claude/skills/([a-z0-9-]+)/", text):
            problems.append(f"{rel}: hard-coded path .claude/skills/{m.group(1)}/ (use ${{CLAUDE_SKILL_DIR}})")
        for m in re.finditer(r"\$\{CLAUDE_SKILL_DIR\}/([A-Za-z0-9_./-]+)", text):
            target = os.path.normpath(os.path.join(SKILLS, skill, m.group(1).rstrip(".")))
            if not os.path.exists(target):
                problems.append(f"{rel}: path does not exist: ${{CLAUDE_SKILL_DIR}}/{m.group(1)}")

market = os.path.join(ROOT, ".claude-plugin", "marketplace.json")
for p in [market, os.path.join(ROOT, ".claude", "settings.json")]:
    try:
        json.load(open(p))
    except Exception as e:
        problems.append(f"{os.path.relpath(p, ROOT)}: invalid JSON ({e})")
try:
    listed = {os.path.basename(s.rstrip("/")) for pl in json.load(open(market))["plugins"] for s in pl.get("skills", [])}
    for s in set(skills) - listed:
        problems.append(f"marketplace.json: skill {s} is not listed in the plugin")
    for s in listed - set(skills):
        problems.append(f"marketplace.json: lists {s}, which doesn't exist")
except Exception as e:
    problems.append(f"marketplace.json: {e}")

if problems:
    print("FAIL")
    print("\n".join(f"- {p}" for p in problems))
    sys.exit(1)
print(f"OK: {len(skills)} skills, plugin manifest in sync, all skill paths resolve")
