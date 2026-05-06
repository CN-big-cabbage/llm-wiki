---
title: "Prompt_Engineering"
type: concept
tags: [LLM, 提示工程, AI]
sources: [raw/01-articles/smoke-test.html]
last_updated: 2026-05-06
---

## 定义

Prompt Engineering（提示工程）是指通过精心设计输入提示（Prompt），引导大语言模型（LLM）产生更准确、更有用输出的技术。提示词的质量直接决定模型输出的质量。

## 关键信息

**核心技术：**
- [[Few_Shot_Prompting]]：在提示中提供少量示例，帮助模型理解任务格式
- [[Chain_of_Thought]]：引导模型逐步推理，提升复杂问题的解题质量
- [[ReAct]]：结合推理与行动，让模型能调用外部工具

**核心原则：**
1. 清晰明确地表达任务目标
2. 提供适当的上下文和约束
3. 使用结构化格式提升一致性

**在 AIOps 中的应用：** 提示词质量直接影响大模型在运维场景中的输出可靠性，是 AIOps 大模型落地的关键技术之一。

## 关联连接

- [[摘要-smoke-test]] — 来源
- [[Chain_of_Thought]] — 核心子技术
- [[Few_Shot_Prompting]] — 核心子技术
- [[ReAct]] — 核心子技术
- [[AIOps]] — Prompt Engineering 在运维场景中的应用
- [[RAG]] — 与 RAG 结合增强模型能力
