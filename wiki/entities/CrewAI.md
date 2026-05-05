---
title: "CrewAI"
type: entity
tags: [工具, 框架, 多智能体, 角色扮演, 实体]
sources: [raw/01-articles/agent-patterns.md]
last_updated: 2026-05-05
---

## 定义

CrewAI 是一个基于角色扮演的多 Agent 框架，通过为每个 Agent 分配特定角色和职责来实现任务协作。它简化了 Multi-Agent 系统的构建，使开发者可以快速搭建具有分工的 Agent 团队。

## 核心特性

- **角色扮演**：每个 Agent 具有明确的角色定义和职责
- **任务编排**：支持顺序、并行和条件执行
- **工具集成**：支持自定义工具和 API 调用
- **记忆系统**：支持 Agent 间的共享记忆

## 适用场景

- 内容创作团队（写作、编辑、审核）
- 研究分析任务
- 业务流程自动化
- 需要分工协作的复杂任务

## 关联连接

- [[Multi-Agent]] — CrewAI 的核心应用场景
- [[Orchestrator-Worker]] — CrewAI 支持的协作模式
- [[摘要-agent-patterns]] — 来源文档
