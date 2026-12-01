# Claude Code subagents and skills (how this team is wired)

**Sources**
- https://code.claude.com/docs/en/sub-agents
- https://code.claude.com/docs/en/skills

## Key facts
- Subagents are Markdown files with YAML frontmatter in `.claude/agents/`; required fields `name` and `description`; optional `tools`, `model` (aliases sonnet, opus, haiku), `color`, `skills`.
- The `skills` field preloads the full skill content into the subagent at startup; subagents do not inherit the parent's conversation history.
- Project skills live at `.claude/skills/<name>/SKILL.md` with frontmatter `name` and `description`; descriptions of all skills count against a shared context budget.
- `Agent(type, ...)` in `tools` restricts which subagents an agent may spawn, but this only applies when the agent runs as the main thread (`claude --agent <name>`).
- Read earlier in this project from the official pages; details beyond these were not re-fetched when this note was written.

## How we use it in this project
- Run the orchestrator as the main thread: `claude --agent orchestrator`.
- Meta agent audits `.claude/` for drift.

**Verification:** Fetched from the official docs earlier in this project (session of 30 Nov 2026); not re-fetched for this note.
