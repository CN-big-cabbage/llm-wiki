---
title: "LangChain"
type: entity
tags: [工具, 框架, LLM应用, Agent, RAG, 实体]
sources: [raw/01-articles/langchain-intro.md]
last_updated: 2026-05-05
---

## 定义

LangChain 是目前最流行的 LLM 应用开发框架，由 Harrison Chase 于 2022 年 10 月创立，使用 Python 和 JavaScript 双语言实现。其核心思路是将 LLM 与外部数据和工具连接起来，构建具备记忆、工具调用和多步推理能力的应用。

## 主要模块

- **Model I/O**：统一封装各家 LLM API（OpenAI、Anthropic、Google 等），提供一致的调用接口
- **Retrieval**：RAG 数据接入管道，支持向量数据库、文档加载器
- **Chains**：将多个组件串联成可复用的处理管道
- **Agents**：基于 ReAct 范式的自主工具调用能力
- **Memory**：对话历史管理，支持短期和长期记忆

## 与同类框架对比

| 框架 | 定位 | 优势 |
|------|------|------|
| LangChain | 通用 LLM 框架 | 生态最广，插件最多 |
| LlamaIndex | 专注 RAG | 数据接入更专业 |
| LangGraph | Agent 工作流 | 基于图结构，状态管理更强 |

## 关联连接

- [[Harrison_Chase]] — LangChain 创始人兼 CEO
- [[LangGraph]] — LangChain 团队开发的 Agent 工作流子项目
- [[LlamaIndex]] — 同领域专注 RAG 的竞争框架
- [[ReAct]] — LangChain Agents 模块底层采用的推理范式
- [[RAG]] — LangChain Retrieval 模块的核心应用场景
- [[摘要-langchain-intro]] — 来源文档
