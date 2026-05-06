# Prompt Engineering 基础概念

Prompt Engineering 是指通过精心设计输入提示（Prompt），引导大语言模型（LLM）产生更准确、更有用输出的技术。

## 核心技术

* **Few-Shot Prompting**：在提示中提供少量示例，帮助模型理解任务格式。
* **Chain-of-Thought (CoT)**：引导模型逐步推理，提升复杂问题的解题质量。
* **ReAct**：结合推理与行动，让模型能调用外部工具。

## 主要研究者

Jason Wei（Google Brain）于2022年提出 Chain-of-Thought Prompting，显著提升了模型在数学和逻辑推理任务上的表现。

## 关键原则

1. 清晰明确地表达任务目标
2. 提供适当的上下文和约束
3. 使用结构化格式提升一致性