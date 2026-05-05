# Retrieval-Augmented Generation (RAG) 入门

RAG（检索增强生成）是一种将大型语言模型与外部知识库结合的架构模式，由 Meta AI 于 2020 年提出。

## 核心思路

传统 LLM 的知识被固化在训练参数中，无法更新。RAG 通过在推理阶段动态检索外部文档来弥补这一缺陷：

1. **检索阶段**：用户输入经过 Embedding 模型编码，在向量数据库中检索相似文档
2. **增强阶段**：将检索到的文档片段拼接到 Prompt 中
3. **生成阶段**：LLM 基于增强后的 Prompt 生成最终答案

## 关键组件

- **Embedding 模型**：将文本转为向量，常用 OpenAI text-embedding-ada-002 或 BGE 系列
- **向量数据库**：存储和检索向量，主流选择有 Pinecone、Weaviate、Chroma、Qdrant
- **LLM**：最终生成答案，可接 GPT-4、Claude、Gemini 等

## 适用场景

- 企业私有知识库问答
- 实时信息检索（新闻、股票）
- 长文档问答（合同、报告分析）

## 局限性

- 检索质量直接决定生成质量（Garbage In, Garbage Out）
- Chunk 策略对效果影响显著
- 多跳推理场景下表现不稳定

## 相关人物与工具

- **Patrick Lewis**：RAG 论文第一作者（Meta AI）
- **LangChain**：最流行的 RAG 应用开发框架
- **LlamaIndex**：专注数据接入的 RAG 框架
- **Jerry Liu**：LlamaIndex 创始人
