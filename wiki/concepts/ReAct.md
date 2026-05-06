---
title: "ReAct"
type: concept
tags: [LLM, Agent, 推理, 工具调用]
sources: [raw/01-articles/smoke-test.html]
last_updated: 2026-05-06
---

## 定义

ReAct（Reasoning + Acting）是一种结合推理与行动的提示工程框架，让大语言模型在生成推理步骤的同时，能够调用外部工具（如搜索引擎、计算器、API），并将工具返回结果纳入后续推理，实现更复杂的任务执行能力。

## 关键信息

**核心循环：** 思考（Thought）→ 行动（Action）→ 观察（Observation）→ 循环直至得出最终答案

**与 CoT 区别：** CoT 是纯推理链，ReAct 在推理链中加入了与外部环境的交互能力，是 Agent 框架的重要基础。

**应用场景：** 问答系统（结合搜索）、代码执行、数据库查询等需要调用外部工具的任务。

## 关联连接

- [[摘要-smoke-test]] — 来源
- [[Prompt_Engineering]] — ReAct 是提示工程的高级技术
- [[Chain_of_Thought]] — ReAct 在 CoT 基础上增加行动能力
