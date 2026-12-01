---
name: audit-agent-output
description: "Use when auditing other agents' work for hallucinated facts, unverified claims and scope drift."
---

# audit-agent-output

**Primary:** meta-agent  |  **Supporting:** orchestrator, test-engineer, technical-writer

- Check each claim against the knowledge note or doc it cites; flag any claim without a source.
- Look for code that was never run; say 'unverified' in the report.
- Compare diffs to the ownership map in `docs/expert-roster.md`; flag edits outside the owner's files.
- Output: findings list with severity and a proposed fix.

**Read first:** `knowledge/meta-agent/claude-code-agents-and-skills.md` (the sourced note behind this skill; check its `Verification:` line).
