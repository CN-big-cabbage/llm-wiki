---
title: "Multi-Agent（多智能体协作）"
type: concept
tags: [Agent, 协作, 分工, 概念]
sources: [raw/01-articles/agent-patterns.md]
last_updated: 2026-05-05
---

## 定义

Multi-Agent（多智能体协作）是一种由多个专门化 Agent 分工协作的架构模式。每个 Agent 具有特定的角色和能力，通过协调完成复杂任务。

## 核心拓扑

### 1. Orchestrator-Worker（主控-工作者）
```
Orchestrator（主控 Agent）
    ├── Worker A（子 Agent）
    ├── Worker B（子 Agent）
    └── Worker C（子 Agent）
```
- 主控 Agent 分派任务给子 Agent
- 子 Agent 独立执行并返回结果
- 主控 Agent 汇总并整合结果

### 2. Peer-to-Peer（对等协作）
```
Agent A ←→ Agent B ←→ Agent C
```
- Agent 间平等协商
- 无中心控制节点
- 适合需要多方讨论的任务

### 3. Critic-Actor（生成-审查）
```
Actor（生成者） → Critic（审查者） → 反馈 → Actor → ...
```
- 一个 Agent 生成，另一个 Agent 审查
- 通过迭代提升质量
- 适合需要质量控制的任务

## 主流框架

| 框架 | 特点 | 适用场景 |
|------|------|----------|
| [[AutoGen]] | 微软出品，对话驱动 | 研究、原型 |
| [[CrewAI]] | 角色扮演，任务编排 | 内容创作、业务流程 |
| [[LangGraph]] | 图结构，状态管理 | 复杂 Agent 工作流 |

## 适用场景

- **内容创作团队**：写作、编辑、审核分工
- **研究分析**：数据收集、分析、报告生成
- **软件开发**：需求、设计、编码、测试协作
- **客户服务**：多轮对话、问题转接、知识库查询

## 挑战

- **协调开销**：Agent 间通信和同步的开销
- **一致性**：确保多个 Agent 输出的一致性
- **错误传播**：子 Agent 错误可能影响整体结果
- **成本控制**：多 Agent 调用导致 Token 消耗倍增

## 关联连接

- [[ReAct]] — 单 Agent 基础模式
- [[AutoGen]] — Multi-Agent 框架
- [[CrewAI]] — Multi-Agent 框架
- [[LangGraph]] — Multi-Agent 框架
- [[Andrew_Ng]] — Agentic Workflow 概念提出者
- [[摘要-agent-patterns]] — 来源文档
