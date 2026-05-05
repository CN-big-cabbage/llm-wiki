# Wiki Index

本知识库是关于大语言模型（LLM）提示工程的综合知识库，整合自 Google、Anthropic、OpenAI 等机构的官方文档和最佳实践。

---

## Sources（来源摘要）

- [[摘要-gemini-api-prompting-strategies]] — Google Gemini API 提示设计策略中文指南
- [[摘要-prompt-engineering-2025-guide-promptbuilder]] — Prompt Engineering 2025 完整指南（PromptBuilder）
- [[摘要-ai-prompt-engineering-2025-2026-espo]] — AI 提示工程完整指南 2025-2026（Espo.ai）
- [[摘要-complete-prompt-engineering-guide-2025]] — 完整提示工程指南 2025（BrilliantPrompts）
- [[摘要-anthropic-prompting-best-practices]] — Anthropic Claude 提示最佳实践（官方）
- [[摘要-google-prompt-engineering-whitepaper]] — Google Prompt Engineering 白皮书（官方）
- [[摘要-5c-prompt-contracts-paper]] — 5C Prompt Contracts 研究论文
- [[摘要-agent-patterns]] — LLM Agent 设计模式：ReAct、Plan-and-Execute、Multi-Agent
- [[摘要-rag-intro]] — RAG（检索增强生成）入门介绍
- [[摘要-2026-05-05-wiki-setup]] — LLM Wiki 知识库搭建会议记录
- [[摘要-langchain-intro]] — LangChain 框架入门：核心模块与同类框架对比
- [[摘要-prompt-engineering-full-course]] — Tech With Tim 提示工程完整视频课程（11 项实用技巧）

---

## Entities（实体）

### 公司/组织
- [[Google]] — 全球领先的科技公司，Gemini 模型开发者
- [[Anthropic]] — AI 安全研究公司，Claude 模型开发者

### 模型/产品
- [[Gemini]] — Google 的大型语言模型家族
- [[Claude]] — Anthropic 的大型语言模型家族

### 人物
- [[Yao_Shunyu]] — ReAct 论文作者（普林斯顿大学）
- [[Andrew_Ng]] — Agentic Workflow 概念提出者
- [[Harrison_Chase]] — LangChain 创始人
- [[Patrick_Lewis]] — RAG 论文第一作者（Meta AI）
- [[Jerry_Liu]] — LlamaIndex 创始人

### 框架/工具
- [[LangChain]] — 最流行的通用 LLM 应用开发框架，生态最广
- [[LangGraph]] — LangChain 团队的 Agent 工作流框架
- [[AutoGen]] — 微软多 Agent 对话框架
- [[CrewAI]] — 角色扮演式多 Agent 框架
- [[LlamaIndex]] — 专注数据接入的 RAG 框架

---

## Concepts（概念）

### 核心概念
- [[Prompt_Engineering]] — 提示工程：设计与优化 LLM 输入的技术学科
- [[Context_Engineering]] — 上下文工程：从单个提示到系统上下文管理的范式转变

### 提示技术
- [[Zero_Shot_Prompting]] — 零样本提示：无示例直接提问
- [[Few_Shot_Prompting]] — 少样本提示：通过示例引导模型
- [[Chain_of_Thought]] — 思维链：要求模型展示推理步骤
- [[Interview_Style_Prompting]] — 面试式提示：让模型主动向用户提问以收集上下文
- [[Temperature]] — LLM 温度参数：控制输出随机性与确定性

### 提示框架
- [[5C_Framework]] — 5C Prompt Contract：极简、token高效的提示设计框架
- [[APE_Framework]] — APE 框架：Action + Purpose + Expectation
- [[CO-STAR_Framework]] — CO-STAR 框架：内容创作专用框架
- [[RISEN_Framework]] — RISEN 框架：复杂多步骤任务框架
- [[CRAFT_Framework]] — CRAFT 框架：Context + Role + Action + Format + Tone
- [[POWER_Framework]] — POWER 框架：Purpose + Output + Working + Examples + Refinement

### 高级技术
- [[ReAct]] — ReAct：推理与行动结合的 Agent 范式
- [[Tree_of_Thoughts]] — 思维树：同时探索多条推理路径
- [[RAG]] — 检索增强生成：结合外部知识库

### Agent 设计模式
- [[Plan-and-Execute]] — 规划-执行分离的 Agent 模式
- [[Multi-Agent]] — 多智能体协作架构
- [[Agentic_Workflow]] — 智能体工作流：多 Agent 协作范式

### RAG 核心组件
- [[Embedding_Model]] — 文本向量化模型
- [[Vector_Database]] — 向量数据库：存储和检索高维向量

---

## Syntheses（综合分析）

- [[5c-prompt-markdown-note-taking]] — 基于 5C Framework 的 Markdown 知识笔记撰写提示词模板
- [[langchain-vs-llamaindex]] — LangChain vs LlamaIndex 框架对比分析

（待创建：模型特性对比等）

---

*最后更新：2026-05-05*
