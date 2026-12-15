#!/usr/bin/env bash
# Apply the standard GitHub rules to a repo: squash-only merges, auto-delete merged branches,
# and protect main (changes via PR, the named CI check must pass, no force-push or deletion).
# Usage: protect.sh <owner/repo> [required-check-name]
set -euo pipefail
repo="$1"; check="${2:-}"
gh api -X PATCH "repos/$repo" -F allow_squash_merge=true -F allow_merge_commit=false -F allow_rebase_merge=false \
  -F delete_branch_on_merge=true -f squash_merge_commit_title=PR_TITLE -f squash_merge_commit_message=PR_BODY >/dev/null
if [ -n "$check" ]; then
  checks="{\"strict\":false,\"contexts\":[\"$check\"]}"
else
  checks="null"
fi
gh api -X PUT "repos/$repo/branches/main/protection" --input - >/dev/null <<JSON
{"required_status_checks": $checks,
 "enforce_admins": false,
 "required_pull_request_reviews": {"required_approving_review_count": 0},
 "restrictions": null,
 "allow_force_pushes": false,
 "allow_deletions": false,
 "required_linear_history": true}
JSON
gh api "repos/$repo/branches/main/protection" \
  -q '"main protected: checks=\(.required_status_checks.contexts // []) PR-required=\(.required_pull_request_reviews != null) force-push=\(.allow_force_pushes.enabled) deletions=\(.allow_deletions.enabled) linear=\(.required_linear_history.enabled)"'
