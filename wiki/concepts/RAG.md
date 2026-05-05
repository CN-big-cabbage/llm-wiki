---
title: "RAG（检索增强生成）"
type: concept
tags: [架构, 检索, 知识库, 概念]
sources: [raw/01-articles/rag-intro.md]
last_updated: 2026-05-05
---

## 定义

RAG（Retrieval-Augmented Generation，检索增强生成）是一种将大型语言模型与外部知识库结合的架构模式，由 Meta AI 于 2020 年提出。它通过在推理阶段动态检索外部文档来弥补 LLM 知识固化和时效性不足的问题。

## 核心流程

```
用户输入 → Embedding → 向量检索 → 拼接 Prompt → LLM 生成 → 输出
```

### 三阶段流程

1. **检索阶段**：用户输入经过 Embedding 模型编码，在向量数据库中检索相似文档
2. **增强阶段**：将检索到的文档片段拼接到 Prompt 中
3. **生成阶段**：LLM 基于增强后的 Prompt 生成最终答案

## 关键组件

### 1. Embedding 模型
- 将文本转换为向量表示
- 常用模型：OpenAI text-embedding-ada-002、BGE 系列
- 详见 [[Embedding_Model]]

### 2. 向量数据库
- 存储和检索向量
- 主流选择：Pinecone、Weaviate、Chroma、Qdrant
- 详见 [[Vector_Database]]

### 3. LLM
- 最终生成答案
- 可接 GPT-4、Claude、Gemini 等

## 适用场景

- **企业私有知识库问答**：内部文档、FAQ、产品手册
- **实时信息检索**：新闻、股票、天气等时效性信息
- **长文档问答**：合同、报告、论文分析

## 局限性

- **检索质量依赖**：Garbage In, Garbage Out
- **Chunk 策略敏感**：分块方式对效果影响显著
- **多跳推理不稳定**：需要多步推理的复杂问题表现不佳
- **上下文窗口限制**：检索结果受 token 限制

## 最佳实践

1. **Chunk 策略**：根据文档类型选择合适的分块大小（通常 256-1024 tokens）
2. **检索优化**：使用混合检索（向量 + 关键词）提升召回率
3. **重排序**：对检索结果进行重排序，提升相关性
4. **上下文压缩**：提取关键信息，减少 token 消耗

## 关联连接

- [[Patrick_Lewis]] — RAG 论文第一作者
- [[Embedding_Model]] — RAG 的关键组件
- [[Vector_Database]] — RAG 的关键组件
- [[Context_Engineering]] — RAG 是其重要应用场景
- [[LlamaIndex]] — RAG 应用开发框架
- [[LangChain]] — RAG 应用开发框架
- [[摘要-rag-intro]] — 来源文档
