# Project Docs

**English** | [简体中文](README.zh-CN.md)

**Latest release:** [v0.7.0](https://github.com/eddiez529/manage-project-docs/releases/tag/v0.7.0) (matches `main`) · [Design](https://github.com/eddiez529/manage-project-docs/blob/f8b431c52ab46b6085fae36f645eda3983de95ee/docs/skills/manage-project-docs/DESIGN.md) · [State](https://github.com/eddiez529/manage-project-docs/blob/f8b431c52ab46b6085fae36f645eda3983de95ee/docs/skills/manage-project-docs/STATE.md) · [Verification](https://github.com/eddiez529/manage-project-docs/blob/f8b431c52ab46b6085fae36f645eda3983de95ee/docs/skills/manage-project-docs/VERIFICATION.md)

Every fresh agent session starts from scratch. You spend an hour tracking down a subtle bug or settling why two modules stay separate—and a week later a new session steps on the exact same rake, or drops another `NOTES_FINAL_v2.md` into `docs/`.

**Project Docs** helps coding agents decide which verified lessons, procedures, and decisions are actually worth keeping, write them into the right existing file, and keep them easy to find next time. When docs grow messy or drift from reality, it also helps audit, simplify, and repair them without tearing down a layout that works.

## What it helps with

- **Keep lessons that actually matter.** Turn verified fixes and non-obvious workflows into clear guides, rules, or decision notes instead of losing them in chat history.
- **Pick up without repeating dead ends.** Follow the repo's normal entry points, check whether earlier conditions still apply, and avoid retrying a route that already failed.
- **Keep one source of truth.** Update the existing owner doc instead of spawning duplicate summaries, keep current facts separate from frozen history, and update docs that depend on the change.
- **Stay light on ordinary work.** When current docs already cover the task, keep moving—no forced post-task essays and no gratuitous reorganizing.

## What good project docs look like

A new session should be able to find the current state, the decision behind it, and the next check from one entry point. Here's what that can look like in a growing project:

```text
AGENTS.md              Where to start, which rules apply, and where to make updates
docs/
  STATE.md             Where things stand, what's pending, and what to do next
  DESIGN.md            Design decisions, constraints, and the reasons behind them
  RUNBOOK.md           Procedures you can repeat, including prerequisites
  VERIFICATION.md      What was checked, what passed, and where to find the evidence
```

For a small project, these can be sections in a single working guide. If you already have a useful README, ADRs, or a docs index, keep those entry points and give each fact one place to be maintained. Write the current snapshot so someone can resume from it, and link back to dated decisions and test results as needed.

Start with the [working guide template](../../../skills/manage-project-docs/assets/templates/project-doc-starter.md) if you need one, or add a short [continuity anchor](../../../skills/manage-project-docs/assets/templates/continuity-anchor.md) to your existing entry point.

## A quick example

Suppose you spend an hour figuring out why a scheduled job behaves differently locally than in deployment, and trace it to a subtle configuration mismatch.

Instead of creating a brand-new note that no one will open next month, Project Docs updates the existing runbook and entry guide with the verified steps and the failure condition you hit, leaves past run logs untouched as historical records, and moves on.

## Everyday docs vs. standing project rules

Verified facts, runbooks, and evidence can be maintained directly within your current task. When a lesson calls for adding, changing, or retiring a standing project rule—whether in `AGENTS.md` or a rule section in `README.md`—the Skill proposes the exact wording and effect first, and waits for your confirmation before making it active.

Project Docs works completely on its own. If your repository already uses [Work Charter](https://github.com/eddiez529/work-charter), it follows the existing role and writer ownership automatically.

## How to use it

You can ask in plain language and state whether you want an update or a read-only pass:

- "This workflow is verified. Update the existing project guide so the next session can reuse it."
- "Summarize what we learned and suggest where it belongs—don't write anything yet."
- "Check whether our current entry doc still matches what we verified."
- "Audit and simplify this repo's documentation while keeping the layout that works."

You can also invoke `$manage-project-docs` directly. You don't need it for routine one-line README edits; reach for it when there is a real question about what to preserve, where it belongs, or whether docs have drifted.

## Install and verify

The installable seven-file Skill package lives in [`skills/manage-project-docs/`](../../../skills/manage-project-docs).

In Codex, install from a reviewed Release commit with `$skill-installer`, pointing to `eddiez529/manage-project-docs`, `--ref <release-commit>`, and `--path skills/manage-project-docs`. It installs to `$CODEX_HOME/skills/manage-project-docs` (and stops if that folder already exists). Compare the installed files against the release, then open a fresh session to confirm the installed copy loads as expected.

To run the repository's local consistency check on a checkout:

```powershell
python -B scripts/check_repository.py --json
```

## More details

Full update, uninstall, and rollback procedures, along with design rationale and release history, live in the repository docs:

- [Design & rationale](https://github.com/eddiez529/manage-project-docs/blob/f8b431c52ab46b6085fae36f645eda3983de95ee/docs/skills/manage-project-docs/DESIGN.md)
- [Current state & lifecycle details](https://github.com/eddiez529/manage-project-docs/blob/f8b431c52ab46b6085fae36f645eda3983de95ee/docs/skills/manage-project-docs/STATE.md)
- [Verification scope](https://github.com/eddiez529/manage-project-docs/blob/f8b431c52ab46b6085fae36f645eda3983de95ee/docs/skills/manage-project-docs/VERIFICATION.md)
- [Evaluation scenarios](https://github.com/eddiez529/manage-project-docs/blob/f8b431c52ab46b6085fae36f645eda3983de95ee/evals/README.md) · [Changelog](https://github.com/eddiez529/manage-project-docs/blob/f8b431c52ab46b6085fae36f645eda3983de95ee/CHANGELOG.md) · [Provenance](https://github.com/eddiez529/manage-project-docs/blob/f8b431c52ab46b6085fae36f645eda3983de95ee/PROVENANCE.md)
