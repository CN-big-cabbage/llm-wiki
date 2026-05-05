---
title: "Agentic Workflow（智能体工作流）"
type: concept
tags: [Agent, 工作流, 自动化, 概念]
sources: [raw/01-articles/agent-patterns.md]
last_updated: 2026-05-05
---

## 定义

Agentic Workflow（智能体工作流）是由 Andrew Ng 提出的概念，指将复杂任务分解为多个 Agent 协作的工作流模式。它强调 Agent 的自主决策和工具调用能力，推动 AI 从单次调用向持续协作的范式转变。

## 核心特征

1. **自主决策**：Agent 能够根据上下文自主选择行动
2. **工具调用**：Agent 可以调用外部工具和 API
3. **持续协作**：多个 Agent 之间可以持续交互
4. **状态管理**：维护任务执行的状态和上下文

## 与其他范式的对比

| 范式 | 交互方式 | 自主性 | 适用场景 |
|------|----------|--------|----------|
| 单次 LLM 调用 | 一问一答 | 无 | 简单问答 |
| Prompt Chain | 链式调用 | 低 | 流程化任务 |
| Agentic Workflow | 持续协作 | 高 | 复杂动态任务 |

## 实现模式

### 1. 顺序执行
```
Agent A → Agent B → Agent C → 结果
```

### 2. 并行执行
```
        ┌─ Agent A ─┐
任务 ──→├─ Agent B ─┼──→ 汇总
        └─ Agent C ─┘
```

### 3. 条件分支
```
任务 → 判断 → Agent A（路径 1）
             → Agent B（路径 2）
```

### 4. 循环迭代
```
任务 → Agent → 评估 → 未达标 → Agent → ...
                   → 达标 → 输出
```

## 关联连接

- [[Andrew_Ng]] — Agentic Workflow 概念提出者
- [[Multi-Agent]] — Agentic Workflow 的实现方式
- [[ReAct]] — Agentic Workflow 的基础模式
- [[Plan-and-Execute]] — Agentic Workflow 的规划模式
- [[摘要-agent-patterns]] — 来源文档
