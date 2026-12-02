# Eddiez Skills

[English](README.md) | **简体中文**

一组在长期个人项目中打磨出来的编程 Agent Skill，用来解决跨会话、跨工具开发时最常反复卡壳的几个问题。每个 Skill 都可以独立使用——按当前痛点单独挑一个装，或者搭配着用都行。

## 按场景挑选

| Skill | 什么时候用得上 | 稳定版 |
|---|---|---|
| [Work Charter](docs/skills/work-charter/README.zh-CN.md) | 任务跨会话，需要分工、审查或交接。 | [v0.13.1](https://github.com/eddiez529/eddiez-skills/releases/tag/work-charter-v0.13.1) |
| [Project Docs](docs/skills/manage-project-docs/README.zh-CN.md) | 换一个会话，也能找到关键决定、验证结果和下一步。 | [v0.7.0](https://github.com/eddiez529/manage-project-docs/releases/tag/v0.7.0) |
| [Use PowerShell Safely](docs/skills/use-powershell-safely/README.zh-CN.md) | 要从 PowerShell 调用其他程序或 WSL，处理引号、编码或进程问题。 | [v0.3.7](https://github.com/eddiez529/eddiez-skills/releases/tag/use-powershell-safely-v0.3.7) |

## 主打：Work Charter

长期的 AI 编程项目很少卡在第一轮提示词，往往卡在三四轮对话之后——上下文走样、并行分支互相撞车，或者谁负责定方案、谁负责审代码、谁负责返工边界模糊。

**Work Charter**给项目立一份轻量的工作约定，让跨会话、跨角色的开发顺利交接并推进到交付：

- **Direct**：一位交付负责人（`D`）从调研、实现跟到自检和修复，只在确有需要时补上恢复检查点或独立审查。
- **Team**：一位统筹人（`O`）负责跨线方案与集成，一位或多位交付负责人（`D`）各自推进并修复本线工作，一位独立审查人（`R`）核对方案与代码、但不代写修复。

快速起手：

```text
$work-charter
这个项目需要分几次对话完成。
请根据接下来的工作量推荐 Direct 或 Team，动手前先列出交付物、
审查安排、恢复检查点和需要守住的边界。
```

完整用法、示例与可选模型预设见 [Work Charter 详情](docs/skills/work-charter/README.zh-CN.md)。

## 单项安装

在 Codex 中，使用稳定版链接里的仓库与标签，再指定详情页所列的 Skill 目录。各 Skill 独立发版。

```text
$skill-installer 从 eddiez529/eddiez-skills 安装 Work Charter，使用 --ref work-charter-v0.13.1 --path skills/work-charter。
```
