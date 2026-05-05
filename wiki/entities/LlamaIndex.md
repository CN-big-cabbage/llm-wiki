---
title: "LlamaIndex"
type: entity
tags: [工具, 框架, RAG, 数据接入, 实体]
sources: [raw/01-articles/rag-intro.md]
last_updated: 2026-05-05
---

## 定义

LlamaIndex 是专注于数据接入的 RAG 应用开发框架，由 Jerry Liu 创立。它提供了丰富的数据连接器和索引策略，简化了 LLM 与私有数据的集成，是构建知识库应用的主流工具。

## 核心特性

- **数据连接器**：支持 PDF、Notion、Slack、Google Drive 等 150+ 数据源
- **索引策略**：向量索引、关键词索引、知识图谱索引
- **查询引擎**：支持语义搜索、混合搜索、子问题分解
- **评估工具**：内置 RAG 评估和优化工具

## 与 LangChain 的区别

| 特性 | LlamaIndex | LangChain |
|------|------------|---------|
| 核心定位 | 数据接入和索引 | 通用 LLM 应用框架 |
| 优势 | 数据连接、索引策略 | Agent、Chain 编排 |
| 适用场景 | 知识库问答 | 复杂 Agent 应用 |

## 关联连接

- [[Jerry_Liu]] — LlamaIndex 创始人
- [[RAG]] — LlamaIndex 的核心应用场景
- [[Embedding_Model]] — LlamaIndex 使用的向量化模型
- [[Vector_Database]] — LlamaIndex 支持的存储后端
- [[LangChain]] — 同领域的竞争框架
- [[摘要-rag-intro]] — 来源文档
