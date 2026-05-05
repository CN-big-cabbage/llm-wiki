---
title: "摘要-2026-05-05-wiki-setup"
type: source
tags: [来源, 会议记录, 项目决策]
sources: [raw/04-meeting_notes/2026-05-05-wiki-setup.md]
last_updated: 2026-05-05
---

## 核心摘要

本次会议确定了 LLM Wiki 知识库的技术架构和目录分工。选用 Karpathy LLM Wiki 理念作为知识管理框架，Obsidian 作为知识图谱浏览器，Claude Code 作为主要 AI 编译引擎。明确了 raw/ 为只读素材层、wiki/ 为编译输出层的分工原则。

## 关键决策

1. **知识管理框架**：Karpathy LLM Wiki 理念
2. **知识图谱工具**：Obsidian
3. **AI 编译引擎**：Claude Code（OpenCode 作为备选）
4. **Skills 格式**：Claude Code 原生格式（.claude/skills/）

## 待办事项

- 测试 ingest skill 是否正常工作
- 测试 query skill 能否检索到摄入内容
- 测试 lint 能否检出死链

## 关联连接

- [[Prompt_Engineering]] — Wiki 核心知识领域
- [[RAG]] — 待摄入的知识领域
- [[ReAct]] — 待摄入的知识领域
