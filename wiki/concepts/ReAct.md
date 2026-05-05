---
title: "ReAct（Reasoning + Acting）"
type: concept
tags: [Agent, 框架, 推理, 工具调用, 概念]
sources: [raw/01-articles/agent-patterns.md]
last_updated: 2026-05-05
---

## 定义

ReAct（Reasoning + Acting）是一种将推理与行动结合的 LLM Agent 范式，由 Yao Shunyu 等人于 2022 年在 Google 和普林斯顿大学联合提出。它采用"思考 → 行动 → 观察"的循环模式，使 LLM 能够连续调用工具直到完成目标。

## 核心机制

```
思考 (Thought) → 行动 (Action) → 观察 (Observation) → 思考 → ...
```

### 循环流程

1. **思考（Thought）**：分析当前状态，制定下一步计划
2. **行动（Action）**：执行具体操作（调用工具、搜索、计算等）
3. **观察（Observation）**：获取行动结果
4. **循环**：基于观察结果继续思考，直到任务完成

## 与 Chain-of-Thought 的关系

| 特性 | Chain-of-Thought | ReAct |
|------|------------------|-------|
| 推理方式 | 纯推理链 | 推理 + 行动 |
| 工具调用 | 不支持 | 支持 |
| 外部交互 | 无 | 有 |
| 适用场景 | 推理任务 | Agent 任务 |

## 优势

- **可解释性**：思考过程透明可见
- **可靠性**：通过观察验证行动结果
- **灵活性**：支持任意工具调用
- **通用性**：适用于各种任务类型

## 局限性

- **Token 消耗**：每次循环都需要输出思考过程
- **延迟**：多步循环增加响应时间
- **错误累积**：长链推理中错误可能累积

## 关联连接

- [[Chain_of_Thought]] — ReAct 的推理基础
- [[Yao_Shunyu]] — ReAct 论文作者
- [[Agent]] — ReAct 是 Agent 的核心模式
- [[LangGraph]] — 支持 ReAct 的框架
- [[摘要-agent-patterns]] — 来源文档
