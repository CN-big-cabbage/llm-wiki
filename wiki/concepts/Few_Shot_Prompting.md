---
title: "Few_Shot_Prompting"
type: concept
tags: [LLM, 提示工程, 示例学习]
sources: [raw/01-articles/smoke-test.html]
last_updated: 2026-05-06
---

## 定义

Few-Shot Prompting 是一种提示工程技术，通过在提示中提供少量（通常2-10个）输入输出示例，帮助大语言模型理解任务格式和期望输出，从而无需微调模型权重即可适应新任务。

## 关键信息

**与 Zero-Shot 对比：** Zero-Shot 不提供示例，直接描述任务；Few-Shot 提供示例，让模型通过上下文学习（In-Context Learning）推断任务规律。

**适用场景：** 格式化输出任务、分类任务、翻译任务等有明确输入输出模式的场景。

## 关联连接

- [[摘要-smoke-test]] — 来源
- [[Prompt_Engineering]] — Few-Shot 是提示工程的基础技术
- [[Chain_of_Thought]] — Few-Shot CoT 是两者的结合
