# Wiki 操作日志

---

## [2026-05-05] ingest | 摄入 Prompt Engineering Full Course 视频转录
- **变更**: 新增 [[摘要-prompt-engineering-full-course]], [[Interview_Style_Prompting]], [[Temperature]]; 更新 [[Few_Shot_Prompting]], [[Chain_of_Thought]], [[index.md]]
- **冲突**: 无
- **归档**: raw/03-transcripts/Prompt Engineering Full Course.md → raw/09-archive/; 同步归档 2026-04-12 批次已处理未归档文件（4 篇文章 + 2 篇论文）

---

## [2026-05-05] ingest | 摄入 LangChain 入门介绍文章
- **变更**: 新增 [[摘要-langchain-intro]], [[LangChain]]; 更新 [[Harrison_Chase]], [[index.md]]
- **冲突**: 无

---

## [2026-04-12] ingest | 批量摄入提示工程核心资料

### 处理文件清单

**Articles（5 篇）：**
- `raw/01-articles/提示设计策略  _  Gemini API.md` — Google Gemini 中文指南
- `raw/01-articles/Prompt Engineering in 2025_ Complete Guide for ChatGPT, Claude, and Gemini.md` — PromptBuilder 指南
- `raw/01-articles/The Complete Guide to AI Prompt Engineering in 2025-2026.md` — Espo.ai 指南
- `raw/01-articles/The Complete Prompt Engineering Guide (2025).md` — BrilliantPrompts 指南
- `raw/01-articles/Prompting best practices-Anthropic.md` — Anthropic 官方最佳实践

**Papers（2 篇）：**
- `raw/02-papers/Goolge-Prompt-Engineering-whitepaper.pdf` — Google 官方白皮书（65 页）
- `raw/02-papers/5C Prompt Contracts .pdf` — 5C 提示契约研究论文

### 创建的来源摘要（7 个）

| 文件 | 描述 |
|------|------|
| [[摘要-gemini-api-prompting-strategies]] | Gemini API 提示设计策略 |
| [[摘要-prompt-engineering-2025-guide-promptbuilder]] | Prompt Engineering 2025 完整指南 |
| [[摘要-ai-prompt-engineering-2025-2026-espo]] | AI 提示工程 2025-2026 指南 |
| [[摘要-complete-prompt-engineering-guide-2025]] | 完整提示工程指南 2025 |
| [[摘要-anthropic-prompting-best-practices]] | Anthropic 提示最佳实践 |
| [[摘要-google-prompt-engineering-whitepaper]] | Google 提示工程白皮书 |
| [[摘要-5c-prompt-contracts-paper]] | 5C Prompt Contracts 论文 |

### 创建的概念页面（5 个）

| 页面 | 类型 | 核心内容 |
|------|------|----------|
| [[Prompt_Engineering]] | 核心概念 | 提示工程总览、七大要素、技术分类 |
| [[5C_Framework]] | 框架 | 5C 提示契约框架详解 |
| [[Chain_of_Thought]] | 技术 | 思维链技术、Zero-shot/Few-shot CoT |
| [[Few_Shot_Prompting]] | 技术 | 少样本提示最佳实践 |
| [[Context_Engineering]] | 范式 | 从提示工程到上下文工程的转变 |

### 创建的实体页面（4 个）

| 页面 | 描述 |
|------|------|
| [[Google]] | Google 公司及其 AI 产品 |
| [[Anthropic]] | Anthropic 公司及其安全研究 |
| [[Gemini]] | Google Gemini 模型家族特性 |
| [[Claude]] | Anthropic Claude 模型家族特性 |

### 冲突与发现

**知识冲突（已标注）：**
- 在 [[5C_Framework]] 页面中记录了「5C vs 复杂 DSL 之争」的知识冲突

**重要发现：**
1. **提示长度悖论**：研究表明 150-300 词是最佳长度，超过 3,000 tokens 性能显著下降
2. **CoT 悖论**：现代推理模型（GPT-5, Claude 4, Gemini 3）内部自动推理，显式 CoT 反而可能有害
3. **5C 效率优势**：平均仅需 54 tokens 输入，比 DSL 节省 6 倍以上
4. **Gemini 简化趋势**：Gemini 3 不再需要复杂提示工程，建议使用简化提示
5. **Context Engineering 范式**：行业正在从单个提示优化转向系统上下文管理

### 更新文件
- [[index.md]] — 重新组织了总目录结构
- [[log.md]] — 记录本次操作（本条目）

### 归档操作
所有 7 个源文件已移动至 `raw/09-archive/` 目录。

---

## [2026-04-12] query | 基于 5C Framework 设计 Markdown 笔记提示词

- **查询**: 根据 5C Framework 设计撰写 Markdown 格式知识笔记的提示词
- **引用**: [[5C_Framework]]
- **输出**: 已创建 synthesis 文件 [[5c-prompt-markdown-note-taking]]
- **更新**: [[index.md]] 已注册新 synthesis

### 提示词特色
- 遵循 5C 框架：Character/Cause/Constraint/Contingency/Calibration
- Token 高效（约 150 tokens）
- 包含完整的使用示例和变体建议
- 内置质量自检机制（Calibration）

---

## [2026-04-12] lint | 知识库健康检查

### ✅ 绿灯项
- 所有来源页面均有双向链接引用
- 所有概念页面均有双向链接引用
- 所有实体页面均有双向链接引用
- 新知识冲突已正确标注

### ⚠️ 黄灯项
- **8 个未同步索引（文件不存在但 index.md 已注册）**：
  - [[Zero_Shot_Prompting]] — 计划中，待创建
  - [[APE_Framework]] — 计划中，待创建
  - [[CO-STAR_Framework]] — 计划中，待创建
  - [[RISEN_Framework]] — 计划中，待创建
  - [[CRAFT_Framework]] — 计划中，待创建
  - [[POWER_Framework]] — 计划中，待创建
  - [[ReAct]] — 计划中，待创建
  - [[Tree_of_Thoughts]] — 计划中，待创建
  - [[RAG]] — 计划中，待创建

- **10 个死链（页面引用不存在的文件）**：
  - [[Constitutional_AI]]（被 Anthropic.md 引用）
  - [[Adaptive_Thinking]]（被 Anthropic.md、Claude.md 引用）
  - [[Agentic_Systems]]（被 Anthropic.md、Context_Engineering.md 引用）
  - [[Token_Efficiency]]（被 5C_Framework.md、摘要-5c-prompt-contracts-paper.md 引用）
  - [[Prompt_Design]]（被 5C_Framework.md、摘要-5c-prompt-contracts-paper.md 引用）
  - [[DSL_Prompting]]（被 5C_Framework.md 引用）
  - [[ChatGPT]]（被 摘要-complete-prompt-engineering-guide-2025.md 引用）
  - [[DeepMind]]（被 Google.md 引用）

### ❌ 红灯项
- **1 个待解决的知识冲突**：
  - [[5C_Framework]] 页面中记录的「5C vs 复杂 DSL 之争」（概念性标注，待补充具体冲突内容）

### 🛠️ 下一步行动
1. **高优先级**：创建核心概念页面（Zero_Shot_Prompting、ReAct、RAG）
2. **中优先级**：创建框架页面（APE、CO-STAR、RISEN、CRAFT、POWER）
3. **低优先级**：补充辅助概念（Constitutional_AI、DeepMind、Token_Efficiency 等）
4. **可选**：完善 5C_Framework 的知识冲突区块，补充具体争议点

### 统计
- 总文件数：19 个（不含 index/log）
- 存在页面：19 个
- 孤儿页面：0 个
- 未同步索引：8 个（计划中的框架/技术）
- 死链：10 个（辅助/补充概念）
- 知识冲突：1 个（概念性标注）

---

## [2026-05-05] ingest | 摄入 Agent 设计模式与 RAG 入门资料

### 处理文件清单

**Articles（2 篇）：**
- `raw/01-articles/agent-patterns.md` — LLM Agent 设计模式
- `raw/01-articles/rag-intro.md` — RAG 入门介绍

**Meeting Notes（1 篇）：**
- `raw/04-meeting_notes/2026-05-05-wiki-setup.md` — Wiki 搭建会议记录

### 创建的来源摘要（3 个）

| 文件 | 描述 |
|------|------|
| [[摘要-agent-patterns]] | LLM Agent 设计模式：ReAct、Plan-and-Execute、Multi-Agent |
| [[摘要-rag-intro]] | RAG（检索增强生成）入门介绍 |
| [[摘要-2026-05-05-wiki-setup]] | LLM Wiki 知识库搭建会议记录 |

### 创建的实体页面（9 个）

| 页面 | 类型 | 描述 |
|------|------|------|
| [[Yao_Shunyu]] | 人物 | ReAct 论文作者（普林斯顿大学） |
| [[Andrew_Ng]] | 人物 | Agentic Workflow 概念提出者 |
| [[Harrison_Chase]] | 人物 | LangChain 创始人 |
| [[Patrick_Lewis]] | 人物 | RAG 论文第一作者（Meta AI） |
| [[Jerry_Liu]] | 人物 | LlamaIndex 创始人 |
| [[LangGraph]] | 框架 | LangChain 团队的 Agent 工作流框架 |
| [[AutoGen]] | 框架 | 微软多 Agent 对话框架 |
| [[CrewAI]] | 框架 | 角色扮演式多 Agent 框架 |
| [[LlamaIndex]] | 框架 | 专注数据接入的 RAG 框架 |

### 创建的概念页面（7 个）

| 页面 | 类型 | 核心内容 |
|------|------|----------|
| [[ReAct]] | Agent 模式 | 推理与行动结合的 Agent 范式 |
| [[RAG]] | 架构模式 | 检索增强生成：结合外部知识库 |
| [[Plan-and-Execute]] | Agent 模式 | 规划-执行分离的 Agent 模式 |
| [[Multi-Agent]] | 架构模式 | 多智能体协作架构 |
| [[Agentic_Workflow]] | 范式 | 智能体工作流：多 Agent 协作范式 |
| [[Embedding_Model]] | 组件 | 文本向量化模型 |
| [[Vector_Database]] | 组件 | 向量数据库：存储和检索高维向量 |

### 冲突与发现

**知识冲突：** 无

**重要发现：**
1. **Agent 模式谱系**：ReAct → Plan-and-Execute → Multi-Agent 形成完整的 Agent 设计模式演进路径
2. **RAG 核心组件**：Embedding Model + Vector Database + LLM 构成 RAG 三大支柱
3. **框架竞争格局**：LangGraph、AutoGen、CrewAI 在 Multi-Agent 领域竞争；LlamaIndex 与 LangChain 在 RAG 领域竞争

### 更新文件
- [[index.md]] — 新增 19 个页面条目
- [[log.md]] — 记录本次操作（本条目）

### 归档操作
待执行：3 个源文件将移动至 `raw/09-archive/` 目录。

---

## [2026-05-05] query | LangChain 与 LlamaIndex 区别对比
- **输出**: 已创建 synthesis 文件 [[langchain-vs-llamaindex]]
- **更新**: [[index.md]] 已注册新 synthesis

---
