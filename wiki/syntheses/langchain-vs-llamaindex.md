---
title: "LangChain vs LlamaIndex 框架对比"
type: synthesis
tags: [框架对比, LangChain, LlamaIndex, RAG, Agent, 综合分析]
sources: [LangChain, LlamaIndex, 摘要-langchain-intro, 摘要-rag-intro]
last_updated: 2026-05-05
---

## 核心定位

[[LangChain]] 和 [[LlamaIndex]] 是 LLM 应用开发领域两个最主流的框架，定位截然不同。

- **[[LangChain]]**：通用 LLM 应用开发框架，由 [[Harrison_Chase]] 于 2022 年 10 月创立，目标是将 LLM 与外部数据和工具连接起来，构建具备记忆、工具调用和多步推理能力的应用。
- **[[LlamaIndex]]**：专注数据接入的 RAG 框架，由 [[Jerry_Liu]] 创立，专注于简化 LLM 与私有数据的集成，是构建知识库问答应用的主流工具。

## 功能侧重对比

| 特性 | LlamaIndex | LangChain |
|------|------------|-----------|
| 核心定位 | 数据接入和索引 | 通用 LLM 应用框架 |
| 优势 | 数据连接、索引策略 | Agent、Chain 编排 |
| 适用场景 | 知识库问答 | 复杂 Agent 应用 |
| 生态广度 | 专注 RAG 领域 | 生态最广，插件最多 |

## LangChain 五大核心模块

- **Model I/O**：统一封装各家 LLM API（OpenAI、Anthropic、Google 等），提供一致的调用接口
- **Retrieval**：[[RAG]] 数据接入管道，支持向量数据库、文档加载器
- **Chains**：将多个组件串联成可复用的处理管道
- **Agents**：基于 [[ReAct]] 范式的自主工具调用能力
- **Memory**：对话历史管理，支持短期和长期记忆

## LlamaIndex 核心特性

- **数据连接器**：支持 PDF、Notion、Slack、Google Drive 等 150+ 数据源
- **索引策略**：向量索引、关键词索引、知识图谱索引
- **查询引擎**：支持语义搜索、混合搜索、子问题分解
- **评估工具**：内置 RAG 评估和优化工具

## 选型建议

- 如果要构建**知识库问答系统**，需要高效地将私有数据接入 LLM → 选 [[LlamaIndex]]
- 如果要构建**复杂的 Agent 应用**，需要工具调用、多步推理、Chain 编排 → 选 [[LangChain]]
- 两者并非互斥，实际项目中经常**组合使用**：用 LlamaIndex 做数据检索，用 LangChain 做 Agent 编排

## 关联连接

- [[LangChain]] — 通用 LLM 应用框架
- [[LlamaIndex]] — 专注 RAG 的数据接入框架
- [[Harrison_Chase]] — LangChain 创始人
- [[Jerry_Liu]] — LlamaIndex 创始人
- [[RAG]] — 两者共同涉及的核心应用场景
- [[ReAct]] — LangChain Agents 模块的底层范式
- [[LangGraph]] — LangChain 团队的 Agent 工作流子项目
- [[摘要-langchain-intro]] — 来源文档
- [[摘要-rag-intro]] — 来源文档
