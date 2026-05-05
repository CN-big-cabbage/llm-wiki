# LLM Agent 设计模式

## 什么是 Agent

Agent 是能够感知环境、自主决策并采取行动的 AI 系统。与单次 LLM 调用不同，Agent 具备循环推理能力（ReAct 框架），可以连续调用工具直到完成目标。

## 核心设计模式

### 1. ReAct（Reasoning + Acting）

由 Google 和普林斯顿大学于 2022 年提出，结合推理链（Chain-of-Thought）和工具调用：

```
思考 → 行动 → 观察 → 思考 → ...
```

### 2. Plan-and-Execute

先由 Planner 生成完整计划，再由 Executor 逐步执行。适合复杂多步骤任务。

### 3. Multi-Agent（多智能体协作）

多个专门化 Agent 分工协作，常见拓扑：
- **Orchestrator-Worker**：主控 Agent 分派任务给子 Agent
- **Peer-to-Peer**：Agent 间平等协商
- **Critic-Actor**：一个 Agent 生成，另一个 Agent 审查

## 主要框架

- **LangGraph**：基于图结构的 Agent 工作流，LangChain 团队出品
- **AutoGen**：微软出品，专注多 Agent 对话
- **CrewAI**：角色扮演式多 Agent 框架
- **Claude Code**：Anthropic 出品，专注软件工程场景的 Agent CLI

## 关键挑战

- **幻觉控制**：Agent 在长链推理中容易偏离
- **工具滥用**：需要设计合理的工具调用边界
- **成本控制**：多步推理导致 Token 消耗剧增

## 相关人物

- **Yao Shunyu**：ReAct 论文作者（普林斯顿）
- **Andrew Ng**：提出 Agentic Workflow 概念
- **Harrison Chase**：LangChain 创始人
