# Eddiez Skills

**English** | [简体中文](README.zh-CN.md)

Practical coding-agent Skills built while maintaining long-running personal projects across sessions and harnesses. Each Skill works standalone—pick the one that solves your current bottleneck, or use them together.

## Pick a skill

| Skill | When to use it | Stable release |
|---|---|---|
| [Work Charter](docs/skills/work-charter/README.md) | You need to coordinate work or hand it off across sessions. | [v0.13.1](https://github.com/eddiez529/eddiez-skills/releases/tag/work-charter-v0.13.1) |
| [Project Docs](docs/skills/manage-project-docs/README.md) | A new session needs to find what changed, what was verified, and what comes next. | [v0.7.0](https://github.com/eddiez529/manage-project-docs/releases/tag/v0.7.0) |
| [Use PowerShell Safely](docs/skills/use-powershell-safely/README.md) | A Windows command crosses PowerShell, another program, or WSL. | [v0.3.7](https://github.com/eddiez529/eddiez-skills/releases/tag/use-powershell-safely-v0.3.7) |

## Featured: Work Charter

Long-running coding projects rarely stall on the first prompt—they stall three sessions later, when context drifts, parallel branches step on each other, or nobody is sure who owns the review.

**Work Charter** gives a repository a lightweight working agreement so work keeps moving across handoffs and through to delivery:

- **Direct** keeps one delivery owner (`D`) accountable from investigation through fixes and delivery—adding a recovery checkpoint or independent review only when the task calls for it.
- **Team** brings in an orchestrator (`O`) for cross-workstream plans and integration, one or more delivery owners (`D`) who build and fix their own workstreams, and an independent reviewer (`R`) who checks plans and code without authoring the fixes.

Quick start:

```text
$work-charter
This project will take several conversations to finish.
Recommend Direct or Team for the work ahead, and outline the deliverables,
review plan, recovery checkpoint, and real boundaries before we start.
```

Read the full walkthrough and model-preset notes in the [Work Charter guide](docs/skills/work-charter/README.md).

## Install one skill

In Codex, use the repository and tag from the stable release link, plus the Skill path from its guide. Each Skill has its own releases.

```text
$skill-installer Install Work Charter from eddiez529/eddiez-skills with --ref work-charter-v0.13.1 --path skills/work-charter.
```
