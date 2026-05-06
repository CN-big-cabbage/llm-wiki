---
title: "Chain_of_Thought"
type: concept
tags: [LLM, 推理, 提示工程]
sources: [raw/01-articles/smoke-test.html]
last_updated: 2026-05-06
---

## 定义

Chain-of-Thought（链式推理，CoT）是一种提示工程技术，通过引导大语言模型逐步展示推理过程，而非直接给出答案，从而显著提升模型在复杂问题（尤其是数学和逻辑推理）上的表现。

## 关键信息

**提出背景：** Jason Wei（Google Brain）于2022年提出 Chain-of-Thought Prompting，论文发表后迅速成为提示工程领域的核心技术之一。

**核心思想：** 在提示中加入"让我们一步步思考"或提供推理示例，激励模型展示中间推理步骤，减少跳跃性错误。

**变体：** Zero-Shot CoT（无需示例，仅加"让我们一步步思考"）、Few-Shot CoT（提供带推理过程的示例）

## 关联连接

- [[摘要-smoke-test]] — 来源
- [[Prompt_Engineering]] — CoT 是提示工程的核心技术
- [[Few_Shot_Prompting]] — CoT 的 Few-Shot 变体
- [[ReAct]] — 在 CoT 基础上结合行动能力
- [[Jason_Wei]] — CoT Prompting 的提出者
