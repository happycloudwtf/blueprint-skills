# Context Memory Blueprint

An independent [Agent Skill](https://agentskills.io/specification) for capturing lasting project rules, decisions, and findings before they disappear from the conversation. It tells an agent what is worth retaining, how to distinguish evidence from instructions, where to save it, and how to recover it in a fresh session.

## Use it

```bash
npx skills add happycloudwtf/blueprint-skills --skill context-memory-blueprint
```

Or load or copy [SKILL.md](SKILL.md) and its `references/` directory into your client's documented skill location. For proactive use, add a short reminder to a project instruction file your client actually reads. The skill is not a background listener, and installing it does not change your client's configuration or guarantee that it runs before compaction.

For example, “Whenever you add a skill, add its install command to the hub” is a recurring project rule. Save it in the existing workspace instructions. “I think one CLI command per repository works” is a separate implementation suggestion to verify, not a second rule. An existing authoritative entry is enough; don't duplicate it in private notes.

Use [manual scenarios](references/manual-scenarios.md) to check capture, privacy, and recovery without chat history.

## References and adaptations

| Source | What this skill uses |
| --- | --- |
| [Agent Skills specification](https://agentskills.io/specification) | Portable format, activation through metadata, and optional references without requiring a specific client. |
| [Claude Code memory documentation](https://code.claude.com/docs/en/memory) | The distinction between persistent instructions and learned context, project scoping, and a concise entry point. The skill does not require Claude Code or its memory format. |
| [Michael Nygard: Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) | Small decision records with rationale and status, and explicit supersession when a decision changes. |

## Companion skills

[Documentation](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/documentation-blueprint) covers maintaining authoritative documents; [Project Roadmap](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/project-roadmap-blueprint) covers open work and its next action; [Git Operations](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/git-operations-blueprint) covers keeping private working context out of commits. These links do not install or load other skills.

## License

MIT. See [LICENSE](LICENSE).
