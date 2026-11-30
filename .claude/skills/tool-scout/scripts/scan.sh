#!/usr/bin/env bash
# Offline security scan of a skill / plugin / MCP before installing it.
#   scan.sh <path | https://github.com/owner/repo[/tree/<branch>/<subdir>]>
# Point it at the part that actually gets INSTALLED (e.g. .../tree/main/skills/<name>), not the
# whole repo: benchmarks, tests and docs trigger loud false alarms.
# Uses NVIDIA SkillSpector (Apache-2.0) with --no-llm: nothing is sent to an AI service (only
# dependency names go to OSV.dev for CVE lookups). Installs lazily on first use.
set -euo pipefail
TARGET="${1:?usage: scan.sh <path|github-url>}"
HOME_DIR="${SKILLSPECTOR_HOME:-$HOME/.cache/skillspector}"
if [ ! -x "$HOME_DIR/venv/bin/skillspector" ]; then
  echo "[scan] installing SkillSpector..." >&2
  python3 -m venv "$HOME_DIR/venv"
  "$HOME_DIR/venv/bin/pip" install -q --disable-pip-version-check "skillspector>=2.13,<3"
fi
OUT="$(mktemp -d)"; trap 'rm -rf "$OUT"' EXIT
"$HOME_DIR/venv/bin/skillspector" scan "$TARGET" --recursive --no-llm \
  --format json --output "$OUT/r.json" >/dev/null 2>"$OUT/err" || true   # non-zero = risks found
[ -s "$OUT/r.json" ] || { echo "[scan] failed:" >&2; tail -5 "$OUT/err" >&2; exit 1; }
python3 -I - "$OUT/r.json" <<'EOF'
import json, sys, collections
d = json.load(open(sys.argv[1]))
def show(name, ra, issues):
    print(f"- {name}: {ra.get('severity')} / {ra.get('recommendation')} (score {ra.get('score')}), {len(issues)} finding(s)")
    by = collections.Counter((i.get("severity"), (i.get("location") or {}).get("file", "?").split("/")[0]) for i in issues)
    for (sev, top), n in by.most_common(8):
        print(f"    {n} x {sev} in {top}")
    for i in [i for i in issues if i.get("severity") in ("CRITICAL", "HIGH")][:6]:
        loc = i.get("location") or {}
        print(f"    ! {i.get('severity')} {i.get('id')} {loc.get('file')}:{loc.get('start_line')}  {str(i.get('pattern',''))[:90]}")
if "skills" in d:   # multi-skill report
    for s in d["skills"]:
        show(s.get("skill_name") or s.get("name"),
             {"severity": s.get("risk_severity"), "recommendation": s.get("risk_recommendation"), "score": s.get("risk_score")},
             s.get("findings") or s.get("issues") or [])
else:               # single-skill report
    show((d.get("skill") or {}).get("origin", {}).get("source", "target"), d.get("risk_assessment", {}), d.get("issues", []))
print(f"coverage: {d.get('analysis_completeness',{}).get('coverage_percent')}%")
EOF
echo "Read each flagged line yourself: warning text, docs and test code often trip rules." >&2
