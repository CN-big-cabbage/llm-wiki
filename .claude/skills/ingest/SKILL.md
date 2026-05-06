---
name: ingest
description: 将 raw/ 目录下的原始资料编译到 wiki/ 中。自动调用 markitdown 将 PDF、Word、PPT、Excel、HTML、图片等格式转换为 Markdown 后再处理。处理完成后，将源文件自动移动到 raw/09-archive/ 归档。支持 `/ingest` (扫描 raw/ 下所有未归档文件) 或 `/ingest <path>` (处理指定文件)。当用户提到"摄取"、"导入"、"收入"资料，或要求将文件加入知识库时，也应该触发此技能。绝对忽略 raw/09-archive/ 目录。
user-invocable: true
---

# ingest 技能

## 核心工作流：Inbox & Archive

你正在维护一个 **LLM Wiki**（Obsidian 知识库）。`raw/` 目录是"待处理收件箱"，`wiki/` 是"编译输出层"。

**支持的摄入格式：**
- `.md` — 直接处理，无需转换
- `.pdf`, `.docx`, `.pptx`, `.xlsx`, `.html`, `.csv`, `.json`, `.xml`, `.epub`, `.zip`, `.png`, `.jpg`, `.jpeg` — 自动调用 markitdown 转换为 `.md` 后再处理
- 其他格式 — 跳过并警告用户

**目录结构约定：**
- `raw/01-articles/` — 网页剪藏的 Markdown 文章
- `raw/02-papers/` — 论文和 PDF 文献
- `raw/03-transcripts/` — 视频转录文案
- `raw/09-archive/` — **已处理文件的归档目录，禁止读取**
- `wiki/sources/` — 资料摘要
- `wiki/entities/` — 实体（人物、公司、工具、产品）
- `wiki/concepts/` — 概念（框架、方法论、理论）

## 触发逻辑

1. **用户执行 `/ingest`**：扫描 `raw/` 所有子目录（排除 `09-archive/`），找出待处理文件。
2. **用户执行 `/ingest <path>`**：仅处理指定文件。
3. **隐式触发**：用户说"把这个资料摄入知识库"、"导入这篇文章"时，自动执行 ingest。

## 编译流水线

对每个待处理源文件，严格按以下步骤执行：

### 步骤 0：预处理门（格式判断与转换）

**在读取文件内容之前，先判断文件类型：**

#### 分支 A：文件是 `.md`
直接跳过步骤0，进入步骤1读取内容。

#### 分支 B：文件格式不受支持
支持格式：`.pdf`, `.docx`, `.pptx`, `.xlsx`, `.html`, `.csv`, `.json`, `.xml`, `.epub`, `.zip`, `.png`, `.jpg`, `.jpeg`

若文件扩展名不在上述列表中，**跳过该文件**并向用户报告：
```
跳过：<文件路径>（不支持的格式：.<扩展名>）
```

#### 分支 C：文件格式受支持（非 .md）

**子步骤 C-1：检查同名 .md 是否已存在**

将文件路径中的扩展名替换为 `.md`，得到目标路径（例：`raw/02-papers/paper.pdf` → `raw/02-papers/paper.md`）。

若目标 `.md` 已存在，**暂停**并询问用户：
```
发现已有转换文件：<目标.md路径>
A) 覆盖（重新调用 markitdown 转换）
B) 跳过转换，直接使用已有 .md 进入 ingest
C) 放弃本文件
```
根据用户选择：A → 继续 C-2，B → 跳到步骤1读取已有 .md，C → 终止本文件处理。

**子步骤 C-2：调用 markitdown 转换**

使用 Bash 工具执行：
```bash
conda run -n markitdown markitdown <源文件路径> -o <目标.md路径>
```
例：
```bash
conda run -n markitdown markitdown raw/02-papers/paper.pdf -o raw/02-papers/paper.md
```

若命令执行失败（exit code 非 0），**暂停**并向用户报告错误信息，询问是否跳过本文件。

**子步骤 C-3：质量检查**

转换成功后，读取生成的 `.md` 文件，执行以下检查：

**完整性检查（任一触发则暂停，用户确认后才继续）：**
- 文件为空（0行）→ 报告"致命错误：转换结果为空"，询问是否跳过
- 行数 < 10 行 → 展示完整内容，询问"行数过少（N行），是否正常？[Y/N]"
- 文件大小(KB) / 行数 > 50（启发式阈值，如 500KB 文件仅 10 行）→ 警告"内容可能严重丢失"，询问是否继续

**格式检查（仅提醒，不阻断，在报告中标注）：**
- 全文含 `?` 或 `□` 字符超过 5 处 → 标注"可能存在乱码"
- 全文无任何 `#` 开头的行 → 标注"无标题层级"
- 最后一行字符数 > 50 且不以句号/问号/叹号结尾 → 标注"疑似截断"

**向用户输出转换报告：**
```
转换完成：<源文件> → <目标.md>
行数：N 行 | 大小：X KB
[警告：<格式问题描述>]（如有）
是否继续 ingest？[Y/N]
```
用户回答 Y → 进入步骤1读取转换后的 `.md`；N → 终止本文件处理。

**记录本次转换的中间文件路径**（用于步骤6归档）：
将目标 `.md` 路径记录为 `_converted_md_path`，供步骤6使用。

### 步骤 1：读取源文件

此时文件已确保为 `.md` 格式（原生 `.md` 或经步骤0转换的结果）。使用读取工具完整读取文件内容。

### 步骤 2：提炼核心并翻译

从源文件中提取：
- **核心主旨**：这段资料讲什么（1-2句话）
- **实体**：人物、公司、工具、产品等具体名词
- **概念**：框架、方法论、理论等抽象名词

如果是非中文内容，则翻译成中文。

### 步骤 3：创建来源摘要

在 `wiki/sources/` 创建 Markdown 文件：

```markdown
---
title: "摘要-文件slug"
type: source
tags: [来源, 原始文件]
sources: [raw/01-articles/xxx.md]
last_updated: YYYY-MM-DD
---

## 核心摘要
[3-5句话的核心总结]

## 关联连接
- [[EntityName]] — 关联实体
- [[ConceptName]] — 关联概念
```

文件名使用 kebab-case：`摘要-{文件slug}.md`

### 步骤 4：知识网络化（实体/概念页面）

对于步骤 2 提取的每个实体和概念：

**目标目录：**
- 实体 → `wiki/entities/`
- 概念 → `wiki/concepts/`

**处理逻辑：**
1. 页面不存在 → 按照 CLAUDE.md 的 Frontmatter 规范创建新页面
2. 页面已存在 → 读取现有内容，**增量合并**新信息
3. **发现冲突** → **立即暂停**，向用户报告冲突内容，询问处理方式后再继续

**页面模板：**

```markdown
---
title: "页面名称"
type: entity | concept
tags: [标签]
sources: [关联的源文件]
last_updated: YYYY-MM-DD
---

## 定义
[对该实体/概念的定义]

## 关键信息
[从源文件中提取的详细信息]

## 关联连接
- [[摘要-source-slug]] — 来源
- [[RelatedEntity]] — 相关实体
```

### 步骤 5：更新全局注册表

**更新 `wiki/index.md`：**
按照 CLAUDE.md 规定的格式，将新增页面添加到对应分类下：
- Sources: `[[摘要-source-slug]] — 该资料的核心主旨`
- Entities: `[[EntityName]] — 该实体的身份定义`
- Concepts: `[[ConceptName]] — 该概念的核心定义`

**更新 `wiki/log.md`：**
追加操作日志（Append-only）：
```markdown
## [YYYY-MM-DD] ingest | 操作简述
- **变更**: 新增 [[PageName]]; 更新 [[index.md]]
- **冲突**: 无 (或: 冲突 [[ConflictingPage]], 已暂停等待决策)
```

### 步骤 6：归档源文件

在确认以下全部完成后，执行归档：
- sources 页面已创建
- 实体/概念页面已创建或更新
- index.md 已更新
- log.md 已更新

**归档操作：**

使用 Bash 工具将文件移动到 `raw/09-archive/`：

```bash
mv <源文件路径> raw/09-archive/
```

若步骤0中产生了转换的中间 `.md` 文件（即 `_converted_md_path` 有值），也一并归档：

```bash
mv <_converted_md_path> raw/09-archive/
```

例：处理 `raw/02-papers/paper.pdf` 时，归档：
- `raw/02-papers/paper.pdf` → `raw/09-archive/paper.pdf`
- `raw/02-papers/paper.md`（中间文件）→ `raw/09-archive/paper.md`

**绝对禁止修改源文件内部的文字。**

## 冲突处理流程

当发现新旧知识冲突时：

1. **暂停**：停止当前 ingest 流程
2. **报告**：向用户说明冲突内容（哪个页面、冲突点是什么）
3. **询问**：请用户选择处理方式：
   - A) 保留新旧两者，标注为"知识冲突"
   - B) 用新知识覆盖旧知识
   - C) 放弃本次 ingest
4. **继续**：根据用户选择继续或终止

## 注意事项

- 绝对不读取 `raw/09-archive/` 下的任何文件
- 所有 wiki 页面必须包含 `## 关联连接` 区域，不能产生孤岛页面
- 使用简体中文编写所有内容
- 实体命名使用 TitleCase，概念和来源使用 kebab-case