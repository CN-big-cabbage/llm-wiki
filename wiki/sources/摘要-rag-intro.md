---
title: "摘要-rag-intro"
type: source
tags: [来源, RAG, 检索增强生成, 入门]
sources: [raw/01-articles/rag-intro.md]
last_updated: 2026-05-05
---

## 核心摘要

本文介绍了 RAG（检索增强生成）的基本概念和架构。RAG 由 Meta AI 于 2020 年提出，通过在推理阶段动态检索外部文档来弥补 LLM 知识固化的缺陷。文章涵盖了 RAG 的三阶段流程（检索、增强、生成）、关键组件（Embedding 模型、向量数据库、LLM）以及适用场景和局限性。

## 关键要点

- **三阶段流程**：用户输入 Embedding → 向量检索 → 拼接 Prompt → LLM 生成
- **关键组件**：Embedding 模型（text-embedding-ada-002、BGE）、向量数据库（Pinecone、Weaviate、Chroma、Qdrant）
- **适用场景**：企业私有知识库、实时信息检索、长文档问答
- **局限性**：检索质量决定生成质量、Chunk 策略影响显著、多跳推理不稳定

## 关联连接

- [[RAG]] — 检索增强生成概念详解
- [[Embedding_Model]] — 文本向量化模型
- [[Vector_Database]] — 向量数据库
- [[Patrick_Lewis]] — RAG 论文第一作者
- [[Jerry_Liu]] — LlamaIndex 创始人
- [[LlamaIndex]] — RAG 应用开发框架
- [[Context_Engineering]] — RAG 是其关键组件
