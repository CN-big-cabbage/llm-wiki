---
title: "LangGraph"
type: entity
tags: [工具, 框架, Agent, LangChain, 实体]
sources: [raw/01-articles/agent-patterns.md]
last_updated: 2026-05-05
---

## 定义

LangGraph 是 LangChain 团队推出的基于图结构的 Agent 工作流框架。它将 Agent 的执行流程建模为有向图，支持复杂的状态管理、分支逻辑和循环执行，是构建多步骤 Agent 的主流选择。

## 核心特性

- **图结构建模**：将 Agent 工作流表示为节点和边的有向图
- **状态管理**：内置状态持久化和恢复机制
- **分支与循环**：支持条件分支和循环执行
- **人机协作**：支持 Human-in-the-Loop 审批流程

## 适用场景

- 复杂多步骤任务
- 需要状态管理的 Agent
- 人机协作工作流
- 需要可视化的 Agent 流程

## 关联连接

- [[Harrison_Chase]] — LangChain 创始人
- [[LangChain]] — LangGraph 的基础框架
- [[ReAct]] — LangGraph 支持的 Agent 模式
- [[Plan-and-Execute]] — LangGraph 支持的 Agent 模式
- [[摘要-agent-patterns]] — 来源文档
