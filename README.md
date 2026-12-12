# agent-skills

[English](README.en.md) | 简体中文

[![CI](https://github.com/matrix-ai-labs/agent-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/matrix-ai-labs/agent-skills/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

面向工程实践的开源 Agent Skills 集合。每个 Skill 都遵循 [Agent Skills 开放规范](https://agentskills.io)
（`skills/<name>/SKILL.md`，YAML frontmatter + Markdown 工作流），可用于 Antigravity、Claude Code、Cursor 等支持 Skills 的 Coding Agent。

- **一处维护，多机同步**：`git pull` 即可更新本机所有已安装的 Skill。
- **只收录高信噪比流程**：每个 Skill 解决一个真实、高频、可验证的工程问题。
- **零运行时依赖**：只需 Bash、Git 和 Python 3 标准库。

## Skills

| Skill | 说明 |
| --- | --- |
| [`doc-driven-iterate`](skills/doc-driven-iterate/SKILL.md) | 对照最新文档逐行核对代码，或按文档修改代码，并以有限次数的定时循环迭代复核代码与文档，直至收敛。 |

## 安装

### 方式 A：一键安装（[skills.sh](https://skills.sh) 生态）

```bash
npx skills add matrix-ai-labs/agent-skills
# 只安装单个 Skill
npx skills add matrix-ai-labs/agent-skills --skill doc-driven-iterate
```

### 方式 B：Git 克隆 + 软链接（推荐个人多机同步）

```bash
git clone https://github.com/matrix-ai-labs/agent-skills.git
cd agent-skills
./scripts/install.sh            # 默认链接到 ~/.gemini/config/skills（Antigravity）
```

其它 Agent 用 `--target` 指定目录：

| Agent | 命令 |
| --- | --- |
| Antigravity（默认） | `./scripts/install.sh` |
| Claude Code | `./scripts/install.sh --target ~/.claude/skills` |
| Cursor | `./scripts/install.sh --target ~/.cursor/skills` |
| 项目级共享 | `./scripts/install.sh --target <your-repo>/.agents/skills` |

`install.sh` 是幂等的：已存在的非软链接目录、或指向其它位置的同名软链接都会被跳过，绝不覆盖你的数据。

**更新**：`git pull`（软链接自动指向最新内容，下一轮对话生效）。
**卸载**：`./scripts/install.sh --uninstall [--target <dir>]`（只删除指向本仓库的软链接）。

## 使用示例

安装后直接用自然语言描述任务，Agent 会按需加载对应 Skill：

- **纯核对**：「请逐行检查当前代码库并与最新官方文档比对，把结论写入 `docs/audit.md`，每分钟迭代核对优化一次，共 10 次。」
- **按文档改代码**：「请按 `@plan.md` 修改代码并跑通全量测试，每分钟逐行复核 `git diff` 并同步更新文档，保持设计简单可靠，迭代 10 次后退出。」

## 参与贡献

欢迎提交 Issue 和 PR，请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。提交前在本地运行：

```bash
python3 scripts/validate_skills.py
```

## 安全

本项目公开发布，严禁提交任何个人信息、设备信息、本机绝对路径、凭证或其它项目内容。安全问题请参阅 [SECURITY.md](SECURITY.md)。

## 许可证

[MIT](LICENSE)
