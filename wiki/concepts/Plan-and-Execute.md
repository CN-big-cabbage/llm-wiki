---
title: "Plan-and-Execute"
type: concept
tags: [Agent, 框架, 规划, 执行, 概念]
sources: [raw/01-articles/agent-patterns.md]
last_updated: 2026-05-05
---

## 定义

Plan-and-Execute 是一种将规划与执行分离的 LLM Agent 模式。它先由 Planner 生成完整的执行计划，再由 Executor 逐步执行，适合复杂多步骤任务。

## 核心机制

```
任务输入 → Planner（生成计划） → Executor（逐步执行） → 结果输出
                                    ↑
                                    └─ 可选：Re-planning
```

### 两阶段流程

1. **规划阶段**：Planner 分析任务，生成分步执行计划
2. **执行阶段**：Executor 按计划逐步执行，可选在执行中重新规划

## 与 ReAct 的对比

| 特性 | ReAct | Plan-and-Execute |
|------|-------|------------------|
| 规划方式 | 边思考边行动 | 先规划后执行 |
| 适用场景 | 简单到中等任务 | 复杂多步骤任务 |
| 灵活性 | 高（随时调整） | 中（需重新规划） |
| Token 效率 | 较低（每步都思考） | 较高（计划一次生成） |
| 可预测性 | 低 | 高 |

## 适用场景

- **复杂项目管理**：需要多步骤协调的任务
- **数据分析流程**：数据清洗、转换、分析、可视化
- **内容创作**：大纲、初稿、修改、定稿
- **代码开发**：需求分析、设计、实现、测试

## 实现方式

### LangGraph 实现
```python
from langgraph.graph import Graph

# 创建 Plan-and-Execute 图
graph = Graph()
graph.add_node("planner", planner_agent)
graph.add_node("executor", executor_agent)
graph.add_edge("planner", "executor")
```

## 关联连接

- [[ReAct]] — 对比的 Agent 模式
- [[LangGraph]] — 支持 Plan-and-Execute 的框架
- [[Agent]] — Plan-and-Execute 是 Agent 的核心模式
- [[摘要-agent-patterns]] — 来源文档
