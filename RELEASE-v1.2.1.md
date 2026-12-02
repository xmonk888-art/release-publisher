# 发布助手 v1.2.1 · Release Publisher v1.2.1

发布助手为 Agent Skill 和 Windows 桌面软件准备 GitHub 发行。它把中英文介绍、使用图文、安装入口、独立发行包和公开验收串到同一流程。

## 本版更新

- Agent Skill 首次完整发布前，分别验收双语介绍和安装包。介绍核对首图、工作流程、实测示例、安装与下载入口。
- 上线后打开公开页面复核双语图文，重新下载 ZIP 并单列验收结果。
- 用户明确限定只上传源码、只发包或只更新页面时，按指定范围办理。已有版本按实际功能变化更新资料。

## 安装与调用

[下载 release-publisher-v1.2.1.zip](https://github.com/xmonk888-art/release-publisher/releases/download/v1.2.1/release-publisher-v1.2.1.zip) · [中文介绍](https://github.com/xmonk888-art/release-publisher/blob/v1.2.1/README.md) · [English overview](https://github.com/xmonk888-art/release-publisher/blob/v1.2.1/README.en.md)

解压得到 `release-publisher/`，按客户端支持的技能目录安装。Codex 中可调用 `$release-publisher` 并提供目标项目、版本和发布范围。

## English

Release Publisher prepares GitHub releases for Agent Skills and Windows desktop apps, including bilingual introductions, workflow illustrations, installation instructions, standalone packages, and public verification.

For a first full Agent Skill release, v1.2.1 requires separate checks for the bilingual introduction and installation package before publication. After publication, check the pages and their links independently from the downloaded ZIP. Scope-limited requests and updates to existing releases follow their existing paths.

The rule was reviewed against two actual Product PPT commits. Its initial pages had install and download links but lacked a hero image, workflow diagram, and tested example. The later revision supplied those items. Browser rendering is a separate release check.
