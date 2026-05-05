---
title: "摘要-agent-patterns"
type: source
tags: [来源, Agent, 设计模式, 多智能体]
sources: [raw/01-articles/agent-patterns.md]
last_updated: 2026-05-05
---

## 核心摘要

本文介绍了 LLM Agent 的三大核心设计模式：ReAct（推理+行动循环）、Plan-and-Execute（先规划后执行）和 Multi-Agent（多智能体协作）。文章还梳理了主流 Agent 框架（LangGraph、AutoGen、CrewAI、Claude Code）以及当前面临的主要挑战（幻觉控制、工具滥用、成本控制）。

## 关键要点

- **ReAct 模式**：思考 → 行动 → 观察的循环，结合 CoT 推理与工具调用
- **Multi-Agent 拓扑**：Orchestrator-Worker、Peer-to-Peer、Critic-Actor 三种主要协作模式
- **主要挑战**：长链推理中的幻觉控制、工具调用边界设计、Token 成本管理

## 关联连接

- [[ReAct]] — 推理与行动结合的 Agent 范式
- [[Plan-and-Execute]] — 规划-执行分离的 Agent 模式
- [[Multi-Agent]] — 多智能体协作架构
- [[Yao_Shunyu]] — ReAct 论文作者
- [[Andrew_Ng]] — Agentic Workflow 概念提出者
- [[Harrison_Chase]] — LangChain 创始人
- [[LangGraph]] — 基于图结构的 Agent 框架
- [[AutoGen]] — 微软多 Agent 框架
- [[CrewAI]] — 角色扮演式多 Agent 框架
- [[Chain_of_Thought]] — 思维链技术（ReAct 的基础）
