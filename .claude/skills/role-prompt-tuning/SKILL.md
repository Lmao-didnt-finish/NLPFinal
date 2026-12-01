---
name: role-prompt-tuning
description: "Use when improving an agent's role description, prompt or handoffs after observing failures."
---

# role-prompt-tuning

**Primary:** meta-agent  |  **Supporting:** orchestrator

- Subagent `description` decides delegation: make it specific about when to use the agent.
- Keep descriptions short: all skill/agent descriptions share a context budget.
- Change one thing at a time and record why in `docs/agent-brains.md`.

**Read first:** `knowledge/meta-agent/claude-code-agents-and-skills.md` (the sourced note behind this skill; check its `Verification:` line).
