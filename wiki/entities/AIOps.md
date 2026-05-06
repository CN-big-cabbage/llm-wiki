---
title: "AIOps"
type: entity
tags: [运维, AI, 自动化, 可观测性]
sources: [raw/01-articles/AIOps 试听课.pdf]
last_updated: 2026-05-06
---

## 定义

AIOps（AI for IT Operations）是在 DevOps 基础上，将人工智能和机器学习技术引入 IT 运维，实现运维智能化、自动化的工程实践方法论。其核心目标是用 AI 能力替代或增强传统人工运维中的重复性工作，提升系统稳定性和运维效率。

## 关键信息

**演进路径：** 精益 → 敏捷 → DevOps → AIOps

**大模型在 AIOps 中的核心能力：**
- RAG（检索增强生成）：接入历史故障和专家经验知识库，辅助根因分析
- Function Calling：链式工具调用、意图识别
- JSON Mode：大模型稳定输出结构化数据
- Prompt Engineering：提示词质量决定输出质量

**常用算法分类：**
- 统计分析：ANOVA、标准差、t 检验、皮尔逊相关系数
- 时序预测：SARIMA、LSTM、Prophet
- 异常检测：孤立森林、K 均值聚类、DBSCAN
- 日志聚类：TF-IDF 特征向量 + 聚类算法（K-means、DBSCAN）

**大模型应用挑战：**
- 运维场景容错率低，大模型幻觉难以完全消除
- 数据隐私与合规限制，需支持私有部署
- 高质量运维标注数据和知识库不足
- 实时大量数据处理受 Token 上下文限制

**可观测性工具：** LangSmith（LLM Tracing SaaS）、Langfuse（开源替代）

## 关联连接

- [[摘要-aiops-试听课]] — 来源讲义
- [[DevOps]] — AIOps 的直接前身
- [[RAG]] — AIOps 大模型核心技术
- [[Prompt_Engineering]] — 影响大模型输出质量
- [[精益]] — 思想根源
