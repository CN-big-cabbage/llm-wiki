# LLM Wiki 知识库

基于 [Karpathy 的 LLM Wiki 理念](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) 构建的 Obsidian 知识库，核心思路：将碎片化资料**编译**成结构化、高度相互链接的知识网络，并用 AI 辅助维护和检索。

---

## 系统总览

```mermaid
graph TB
    subgraph 输入层["📥 输入层 (你负责)"]
        A[网页文章<br/>raw/01-articles/] 
        B[论文 PDF<br/>raw/02-papers/]
        C[视频转录<br/>raw/03-transcripts/]
        D[会议笔记<br/>raw/04-meeting_notes/]
    end

    subgraph 转换层["🔄 格式转换层 (自动)"]
        MK[markitdown<br/>PDF/Word/PPT/Excel<br/>HTML/图片 → .md]
    end

    subgraph AI层["🤖 AI 编译层 (Claude 负责)"]
        E[/ingest<br/>编译摄入/]
        F[/query<br/>智能检索/]
        G[/lint<br/>健康巡检/]
    end

    subgraph 知识层["🧠 知识层 (Obsidian 浏览)"]
        H[wiki/sources/<br/>来源摘要]
        I[wiki/concepts/<br/>概念页面]
        J[wiki/entities/<br/>实体页面]
        K[wiki/syntheses/<br/>综合研究]
        L[wiki/index.md<br/>全局目录]
        M[wiki/log.md<br/>操作日志]
    end

    subgraph 归档层["🗃️ 归档层"]
        N[raw/09-archive/<br/>已处理文件]
    end

    A & B & C & D --> MK
    MK -->|非.md 格式| MK
    MK --> E
    A -->|.md 文件| E
    E --> H & I & J & L & M
    E --> N
    F --> K
    G --> L
    L --> F
```

---

## 三大核心操作

### 1. `/ingest` — 摄入新资料

将 `raw/` 中的原始资料编译进 wiki 知识网络。

```mermaid
flowchart TD
    Start([你把资料放入 raw/]) --> Trigger

    Trigger["在 Claude Code 中说：\n'把 raw/ 里的文章摄入知识库'\n或 /ingest &lt;指定路径&gt;"]

    Trigger --> TypeCheck{文件类型判断}
    TypeCheck -->|.md 文件| Read
    TypeCheck -->|PDF/Word/PPT<br/>Excel/HTML/图片等| Convert[调用 markitdown 转换为 .md<br/>conda run -n markitdown markitdown ...]
    TypeCheck -->|不支持的格式| Skip2([⏭️ 跳过并警告])
    Convert --> QualityCheck{质量检查<br/>行数 / 乱码 / 截断}
    QualityCheck -->|可疑| Confirm[⚠️ 暂停：展示报告\n等待你确认 Y/N]
    QualityCheck -->|通过| Read
    Confirm -->|Y| Read
    Confirm -->|N| Skip2
    Read[Claude 读取转换后的 .md 内容]
    Read --> Extract[提取核心主旨 / 实体 / 概念]
    Extract --> Translate{是否为非中文?}
    Translate -->|是| Trans[翻译为简体中文]
    Translate -->|否| Skip[直接处理]
    Trans & Skip --> CreateSource[创建 wiki/sources/摘要-xxx.md]

    CreateSource --> CheckPages{实体/概念页面\n是否已存在?}
    CheckPages -->|不存在| CreateNew[新建 wiki/entities/ 或 wiki/concepts/ 页面]
    CheckPages -->|已存在| Merge[增量合并新信息]
    CheckPages -->|发现冲突| Pause[⚠️ 暂停！向你报告冲突\n等待你决定如何处理]

    CreateNew & Merge --> UpdateIndex[更新 wiki/index.md 目录]
    UpdateIndex --> AppendLog[追加 wiki/log.md 日志]
    AppendLog --> Archive[归档：源文件 + 转换产生的 .md\n一并移入 raw/09-archive/]
    Archive --> Done([✅ 摄入完成])

    Pause --> Decision{你的决定}
    Decision -->|保留两者| KeepBoth[在页面添加\n知识冲突区块]
    Decision -->|覆盖旧知识| Overwrite[更新为新内容]
    Decision -->|放弃| Abort([❌ 终止本次摄入])
    KeepBoth & Overwrite --> UpdateIndex
```

**支持的输入格式：**

| 格式 | 处理方式 |
|------|---------|
| `.md` | 直接读取，无需转换 |
| `.pdf`, `.docx`, `.pptx`, `.xlsx` | 自动调用 markitdown 转换 |
| `.html`, `.csv`, `.json`, `.xml` | 自动调用 markitdown 转换 |
| `.epub`, `.zip`, `.png`, `.jpg` | 自动调用 markitdown 转换 |
| 其他格式 | 跳过并警告 |

**触发示例：**

```
# 处理所有待摄入文件（支持混合格式）
"把 raw/ 里的文章摄入知识库"

# 处理单个文件（任意支持格式）
"/ingest raw/02-papers/paper.pdf"
"/ingest raw/01-articles/article.docx"
"导入这篇文章"
```

---

### 2. `/query` — 检索问答

基于已有 wiki 知识回答你的问题，引用来源使用 `[[双链]]`。

```mermaid
flowchart TD
    Q([你提出问题]) --> Trigger2["在 Claude Code 中说：\n'我的笔记里关于 RAG 是怎么说的'\n或 /query &lt;你的问题&gt;"]
    
    Trigger2 --> ReadIndex[读取 wiki/index.md\n找到相关页面]
    ReadIndex --> SelectPages[筛选最相关的\nconcepts / entities / sources 页面]
    SelectPages --> DeepRead[深度阅读页面内容]
    DeepRead --> Synthesize[综合多个页面\n形成完整回答]
    Synthesize --> Answer[输出带 双链标注 的回答\n每个观点都标明来自哪个页面]
    Answer --> SaveOption{需要保存\n这个回答吗?}
    SaveOption -->|是| SaveSynthesis[保存到 wiki/syntheses/\n并更新 index.md]
    SaveOption -->|否| Done2([✅ 回答完毕])
    SaveSynthesis --> Done2
```

**触发示例：**

```
"我的笔记里关于 RAG 是怎么说的？"
"/query LangChain 和 LlamaIndex 有什么区别？"
"总结一下我知识库里所有关于 Agent 的内容"
```

---

### 3. `/lint` — 健康巡检

扫描 wiki 全局，修复问题，保持知识网络健康。

```mermaid
flowchart TD
    Start3([你发起巡检]) --> Trigger3["在 Claude Code 中说：\n'检查知识库健康状况'\n或 /lint"]
    
    Trigger3 --> Scan[扫描 wiki/ 全部文件]
    
    Scan --> Check1[检查孤岛页面\n没有任何双链指向的页面]
    Scan --> Check2[检查死链\n双链指向不存在的页面]
    Scan --> Check3[检查 index.md\n是否有遗漏的页面]
    Scan --> Check4[检查知识冲突\n同一概念有矛盾描述]
    
    Check1 & Check2 & Check3 & Check4 --> Report[生成巡检报告\n列出所有问题]
    Report --> Fix[逐项修复\n补充双链 / 修正路径 / 更新目录]
    Fix --> Done3([✅ 巡检完成])
```

**触发示例：**

```
"/lint"
"检查知识库健康状况"
"找出所有孤岛页面"
```

---

## 日常工作流

```mermaid
flowchart LR
    Day1["每天：收集资料"] --> Day2["放入 raw/ 对应目录"]
    Day2 --> Day3["执行 /ingest 编译"]
    Day3 --> Day4["用 Obsidian 浏览\n知识图谱"]
    Day4 --> Day5["用 /query 检索问答"]
    Day5 --> Day6["每周 /lint 巡检维护"]
    Day6 --> Day1
```

**推荐节奏：**
- **随时**：用 defuddle 抓取网页 → 存入 `raw/01-articles/`
- **每次学习后**：`/ingest` 编译新资料
- **需要回顾时**：`/query` 检索知识库
- **每周一次**：`/lint` 清理死链和孤岛

---

## 目录结构速查

```
LLM-Wiki-Pang/
├── raw/                    ← 📥 收件箱（你往这里放资料，支持任意格式）
│   ├── 01-articles/        ← 网页剪藏（.md / .html / .docx 等）
│   ├── 02-papers/          ← 论文文献（.pdf / .docx 等）
│   ├── 03-transcripts/     ← 视频/播客转录
│   ├── 04-meeting_notes/   ← 会议笔记
│   └── 09-archive/         ← 已处理文件（自动归档，勿手动操作）
│
├── wiki/                   ← 🧠 知识库（由 Claude 维护，你用 Obsidian 阅读）
│   ├── index.md            ← 全局目录（所有页面的入口）
│   ├── log.md              ← 操作历史记录
│   ├── concepts/           ← 概念：方法论、框架、理论（TitleCase 命名）
│   ├── entities/           ← 实体：人物、公司、工具（TitleCase 命名）
│   ├── sources/            ← 摘要：每个 raw 文件的一对一提炼（kebab-case 命名）
│   └── syntheses/          ← 综合：复杂问题的深度研究报告（kebab-case 命名）
│
├── assets/                 ← 🖼️ 图片、附件
├── CLAUDE.md               ← 🤖 AI 行为规范（不要修改）
└── README.md               ← 📖 本文件
```

---

## 命令速查表

| 你想做什么 | 说什么 / 输入什么 |
|-----------|-----------------|
| 摄入 raw/ 中所有新文件 | `"把 raw/ 里的文章摄入知识库"` |
| 摄入指定文件 | `"/ingest raw/01-articles/xxx.md"` |
| 检索特定知识 | `"/query LangChain 和 LlamaIndex 的区别"` |
| 全局健康检查 | `"/lint"` 或 `"检查知识库健康状况"` |
| 抓取网页转 Markdown | `"/defuddle https://..."` |

---

## 启动方式

```bash
# 进入项目目录，启动 Claude Code
cd ~/Desktop/LLM-Wiki-Pang
claude
```

启动后 `CLAUDE.md` 和 `.claude/skills/` 自动加载，无需额外配置，直接用自然语言操作即可。

---

## 环境安装

### 1. 安装 markitdown（格式转换，首次使用前需完成）

> 项目地址：[github.com/microsoft/markitdown](https://github.com/microsoft/markitdown)  
> 系统要求：Python 3.10+

```bash
# 创建独立 conda 环境（推荐，避免依赖冲突）
conda create -n markitdown python=3.12 -y
conda activate markitdown

# 安装 markitdown（[all] 包含 PDF/Word/PPT/Excel/图片等全部格式支持）
pip install 'markitdown[all]'

# 验证安装
markitdown --version
```

如只需部分格式，可按需安装：

```bash
# 仅安装 PDF + Word + PPT 支持
pip install 'markitdown[pdf,docx,pptx]'
```

| 可选依赖标签 | 支持格式 |
|-------------|---------|
| `[all]` | 所有格式（推荐） |
| `[pdf]` | PDF 文档 |
| `[docx]` | Word 文档 |
| `[pptx]` | PowerPoint |
| `[xlsx]` | Excel |
| `[audio-transcription]` | 音频文件（语音转文字） |
| `[youtube-transcription]` | YouTube 视频转录 |

安装完成后，`/ingest` 会通过 `conda run -n markitdown markitdown ...` 自动调用，**无需手动激活环境**。

### 2. 安装 Claude Code

```bash
npm install -g @anthropic-ai/claude-code
```

---

## 当前知识库状态

> 截至 2026-05-06

- **Sources（来源摘要）**：3 篇
- **Entities（实体）**：4 个（人物 1、工具/产品 2、方法论 1）
- **Concepts（概念）**：6 个
- **Syntheses（综合研究）**：1 篇
