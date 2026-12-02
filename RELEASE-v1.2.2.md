# 发布助手 v1.2.2 · Release Publisher

发布助手为 Agent Skill 和 Windows 软件准备 GitHub 发行，协同制作介绍、图文、安装入口和发行包。本版强化完整 Skill 发布的验收。

## 改进

- 中英文安装话术单独检查。复制后在隔离目录验证固定版本、完整文件和 Codex 识别。
- 桌面与手机实际打开流程图、实测示例。网页只显示加载状态时，记录待检或换成静态图后复验。
- 打包后解压对照双语介绍、图文和运行文件。新增只读脚本，可把候选发布目录、安装代码块和必备素材同 ZIP 逐项对照。
- 公开后分别核验网页、实际安装和下载包。

## 安装

复制到 Codex 对话。

```text
请用 skill-installer 安装发布助手 release-publisher v1.2.2。
安装参数为 --repo xmonk888-art/release-publisher --ref v1.2.2 --path . --name release-publisher --method download。
若已安装，请先报告原路径和版本，保留自定义内容。若仓库下载失败，请用 v1.2.2 Release 的完整 ZIP。安装后检查 Codex 识别和中文列表说明。
```

[下载独立 ZIP](https://github.com/xmonk888-art/release-publisher/releases/download/v1.2.2/release-publisher-v1.2.2.zip) · [中文技能介绍](https://github.com/xmonk888-art/release-publisher/blob/v1.2.2/README.md) · [English overview](https://github.com/xmonk888-art/release-publisher/blob/v1.2.2/README.en.md)

## English

This release verifies copyable installation prompts, isolated full installation, actual rendering of diagrams and examples, and the material inside the final ZIP. Its read-only content checker compares the staged Skill with the release archive. Public page rendering and an installation from the real tag are reviewed separately.

```text
Use skill-installer to install Release Publisher v1.2.2.
Use --repo xmonk888-art/release-publisher --ref v1.2.2 --path . --name release-publisher --method download.
If already installed, report the path and version and preserve customizations. If repository download fails, use the complete v1.2.2 Release ZIP. Check Codex discovery after installation.
```
