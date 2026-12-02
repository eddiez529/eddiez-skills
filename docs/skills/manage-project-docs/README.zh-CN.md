# Project Docs

[English](README.md) | **简体中文**

**最新正式版：** [v0.7.0](https://github.com/eddiez529/manage-project-docs/releases/tag/v0.7.0)（与 `main` 一致）· [设计说明](https://github.com/eddiez529/manage-project-docs/blob/f8b431c52ab46b6085fae36f645eda3983de95ee/docs/skills/manage-project-docs/DESIGN.md) · [当前状态](https://github.com/eddiez529/manage-project-docs/blob/f8b431c52ab46b6085fae36f645eda3983de95ee/docs/skills/manage-project-docs/STATE.md) · [验证范围](https://github.com/eddiez529/manage-project-docs/blob/f8b431c52ab46b6085fae36f645eda3983de95ee/docs/skills/manage-project-docs/VERIFICATION.md)

每一次新开 Agent 会话，上下文都会清零。今天花了一小时才排查出的坑，或者好不容易定下来的模块边界，过一周换个会话很可能再踩一遍——要么就是 `docs/` 里越积越多一次性的 `SUMMARY_v2.md`。

**Project Docs** 帮助编程 Agent 判断哪些经过核实的经验、操作流程和决定真正值得留下来，把它们维护到正确的现有文档里，让下一次工作能直接找到并用上。当项目文档变乱或和现状脱节时，它也能帮忙审计、精简和修复，同时保留原本好用的结构。

## 它能帮你做什么

- **留下真正有用的经验。** 把验证过的排障做法和非显然流程沉淀成清晰的操作说明、规则或决策记录，而不是散落在聊天记录里。
- **接手时不重复踩坑。** 顺着仓库正常入口查资料，核对之前的适用条件有没有变化，避免换了个任务名又走回已知的死胡同。
- **一个事实只留一处主维护点。** 在原有文档里更新，不顺手新建一堆重复总结；区分当前状态和冻结历史，并同步受影响的关联文档。
- **平时保持轻量。** 现有文档已经够用时直接推进工作，不强行写总结，也不乱改原本顺手的目录布局。

## 一套好接手的项目文档长什么样

新会话顺着一个入口，就能弄清目前做到哪、当初为什么这么选、下一步要验证什么。项目逐步长大后，可以这样组织：

```text
AGENTS.md              从哪读起、适用哪些规则、该去哪里更新
docs/
  STATE.md             当前进展、待办和下一步
  DESIGN.md            设计取舍、约束和理由
  RUNBOOK.md           可重复的操作步骤和前置条件
  VERIFICATION.md      验了什么、结果怎样、依据在哪里
```

小项目可以把这些职责写成一份工作指南的几个章节。如果已有好用的 README、决策记录或文档索引，就沿用原入口，让每条事实有一个主维护位置。把当前状态写成能直接接手的快照，过去的决定和检验结果按需链接。

需要从头起步，可以参考[项目工作指南模板](../../../skills/manage-project-docs/assets/templates/project-doc-starter.md)。已有入口时，也可以只补一段[接续导航](../../../skills/manage-project-docs/assets/templates/continuity-anchor.md)。

## 一个具体例子

假设你花了一小时排查某个定时任务为什么本地跑得通、部署后结果却对不上，最后定位到一处隐蔽的配置差异。

Project Docs 不会另建一份下个月没人会翻的新笔记，而是把验证过的步骤和这次踩坑的条件补进原有的操作手册与入口说明，同时保持历史运行记录不动，方便下次会话接手时直接复用。

## 日常文档与长期项目规则

经过核实的事实、操作说明和证据，可以在当前任务内直接维护。如果一条经验意味着要新增、实质修改或废止长期项目规则（不论写在 `AGENTS.md` 还是 `README.md` 里的约束段落），Skill 会先给出具体条文和影响，等你确认后再落盘生效。

Project Docs 可以完全独立使用；如果仓库同时在用 [Work Charter](https://github.com/eddiez529/work-charter)，它会自动沿用既有的角色和写入归属。

## 怎么使用

直接用自然语言说明想要的结果，以及这轮是要直接更新还是只读评估：

- “这套做法已经验证过了，请维护进现有的项目指南，方便下次会话直接复用。”
- “先总结我们这次踩出的经验并建议放在哪里，暂时不要改文件。”
- “核对一下当前入口文档和我们刚验证的结果是不是还一致。”
- “帮忙梳理和精简这个仓库的文档，保留现在好用的目录结构。”

也可以直接调用 `$manage-project-docs`。普通的单行 README 修改不需要动用它；当你需要判断“值不值得记、该记在哪、文档有没有漂移”时再让它介入就行。

## 安装与检查

可安装的七文件 Skill 包位于 [`skills/manage-project-docs/`](../../../skills/manage-project-docs)。

在 Codex 中，可通过 `$skill-installer` 从已审阅的 Release 提交安装，指定 `eddiez529/manage-project-docs`、`--ref <release-commit>` 和 `--path skills/manage-project-docs`。工具会安装到 `$CODEX_HOME/skills/manage-project-docs`（若目录已存在会中止）。安装后核对文件与 Release 一致，再新开一个会话确认能正常加载。

如需在本地检出目录运行仓库一致性检查：

```powershell
python -B scripts/check_repository.py --json
```

## 更多资料

完整的更新、卸载、回退步骤，以及设计理由和发布记录见仓库文档：

- [设计与理由](https://github.com/eddiez529/manage-project-docs/blob/f8b431c52ab46b6085fae36f645eda3983de95ee/docs/skills/manage-project-docs/DESIGN.md)
- [当前状态与生命周期说明](https://github.com/eddiez529/manage-project-docs/blob/f8b431c52ab46b6085fae36f645eda3983de95ee/docs/skills/manage-project-docs/STATE.md)
- [验证范围](https://github.com/eddiez529/manage-project-docs/blob/f8b431c52ab46b6085fae36f645eda3983de95ee/docs/skills/manage-project-docs/VERIFICATION.md)
- [评估场景](https://github.com/eddiez529/manage-project-docs/blob/f8b431c52ab46b6085fae36f645eda3983de95ee/evals/README.md) · [更新日志](https://github.com/eddiez529/manage-project-docs/blob/f8b431c52ab46b6085fae36f645eda3983de95ee/CHANGELOG.md) · [来源映射](https://github.com/eddiez529/manage-project-docs/blob/f8b431c52ab46b6085fae36f645eda3983de95ee/PROVENANCE.md)
