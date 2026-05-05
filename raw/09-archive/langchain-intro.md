# LangChain 入门指南

LangChain 是目前最流行的 LLM 应用开发框架，由 Harrison Chase 于 2022 年 10 月创立，使用 Python 和 JavaScript 双语言实现。

## 核心定位

LangChain 的核心思路是将 LLM 与外部数据和工具连接起来，构建具备记忆、工具调用和多步推理能力的应用。

## 主要模块

- **Model I/O**：统一封装各家 LLM API（OpenAI、Anthropic、Google 等）
- **Retrieval**：RAG 数据接入，支持向量数据库、文档加载器
- **Chains**：将多个组件串联成可复用的处理管道
- **Agents**：基于 ReAct 的自主工具调用能力
- **Memory**：对话历史管理，支持短期和长期记忆

## 与同类框架对比

| 框架 | 定位 | 优势 |
|------|------|------|
| LangChain | 通用 LLM 框架 | 生态最广，插件最多 |
| LlamaIndex | 专注 RAG | 数据接入更专业 |
| LangGraph | Agent 工作流 | 基于图结构，状态管理更强 |

## 相关人物与工具

- **Harrison Chase**：LangChain 创始人兼 CEO
- **LangGraph**：LangChain 团队开发的 Agent 工作流子项目
- **LangSmith**：LangChain 配套的可观测性平台
