# Markitdown × Ingest 集成 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 扩展 `.claude/skills/ingest/SKILL.md`，在原有六步流水线前插入"预处理门"，使 ingest 技能自动调用 markitdown 将非 Markdown 文件转换为 `.md`，并在继续前做质量检查。

**Architecture:** 唯一需要修改的文件是 `.claude/skills/ingest/SKILL.md`（这是 Claude 阅读并遵循的指令文件，不是可执行代码）。改动分四块：① 新增支持格式列表 ② 在步骤1前插入"步骤0：预处理门" ③ 重写步骤1以只读 `.md` ④ 更新步骤6归档逻辑。

**Tech Stack:** markitdown CLI（conda 环境 `markitdown`），Bash（`conda run`），Obsidian Markdown。

---

## 文件变更地图

| 操作 | 路径 | 负责内容 |
|------|------|----------|
| 修改 | `.claude/skills/ingest/SKILL.md` | 全部逻辑变更，一个文件搞定 |
| 测试用例放置 | `raw/02-papers/smoke-test.pdf`（临时） | 冒烟测试用，测后归档 |

---

## Task 1：新增支持格式列表与更新 frontmatter 描述

**Files:**
- Modify: `.claude/skills/ingest/SKILL.md:1-5`

- [ ] **Step 1: 读取当前 frontmatter**

  当前第1-5行内容：
  ```markdown
  ---
  name: ingest
  description: 将 raw/ 目录下的原始资料编译到 wiki/ 中。处理完成后，将源文件自动移动到 raw/09-archive/ 归档。支持 `/ingest` (扫描 raw/ 下所有未归档文件) 或 `/ingest <path>` (处理指定文件)。当用户提到"摄取"、"导入"、"收入"资料，或要求将文件加入知识库时，也应该触发此技能。绝对忽略 raw/09-archive/ 目录。
  user-invocable: true
  ---
  ```

- [ ] **Step 2: 更新 frontmatter description，加入多格式支持说明**

  将 description 改为：
  ```markdown
  ---
  name: ingest
  description: 将 raw/ 目录下的原始资料编译到 wiki/ 中。自动调用 markitdown 将 PDF、Word、PPT、Excel、HTML、图片等格式转换为 Markdown 后再处理。处理完成后，将源文件自动移动到 raw/09-archive/ 归档。支持 `/ingest` (扫描 raw/ 下所有未归档文件) 或 `/ingest <path>` (处理指定文件)。当用户提到"摄取"、"导入"、"收入"资料，或要求将文件加入知识库时，也应该触发此技能。绝对忽略 raw/09-archive/ 目录。
  user-invocable: true
  ---
  ```

- [ ] **Step 3: 在"## 核心工作流"标题下，"目录结构约定"之前新增支持格式说明块**

  在第11行（`你正在维护一个 **LLM Wiki**` 那段）之后，`**目录结构约定：**` 之前插入：

  ```markdown
  **支持的摄入格式：**
  - `.md` — 直接处理，无需转换
  - `.pdf`, `.docx`, `.pptx`, `.xlsx`, `.html`, `.csv`, `.json`, `.xml`, `.epub`, `.zip`, `.png`, `.jpg`, `.jpeg` — 自动调用 markitdown 转换为 `.md` 后再处理
  - 其他格式 — 跳过并警告用户

  ```

- [ ] **Step 4: 提交**

  ```bash
  git add .claude/skills/ingest/SKILL.md
  git commit -m "feat(ingest): 更新 frontmatter 与支持格式列表"
  ```

---

## Task 2：插入"步骤0：预处理门"（格式路由 + markitdown 调用）

**Files:**
- Modify: `.claude/skills/ingest/SKILL.md`（在"## 编译流水线"与"### 步骤 1"之间插入）

- [ ] **Step 1: 定位插入位置**

  找到当前文件中的这一行：
  ```
  ### 步骤 1：读取源文件
  ```
  在它**之前**插入整个步骤0块。

- [ ] **Step 2: 插入"步骤0：预处理门"完整内容**

  ```markdown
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

  ```

- [ ] **Step 3: 提交**

  ```bash
  git add .claude/skills/ingest/SKILL.md
  git commit -m "feat(ingest): 插入步骤0预处理门（格式路由与markitdown调用）"
  ```

---

## Task 3：重写步骤1，去除 PDF 特殊分支

**Files:**
- Modify: `.claude/skills/ingest/SKILL.md`（`### 步骤 1：读取源文件` 节）

- [ ] **Step 1: 找到当前步骤1内容**

  当前步骤1为：
  ```markdown
  ### 步骤 1：读取源文件

  - **如果是 `.md` 文件**：使用读取工具完整读取内容。
  - **如果是 `.pdf` 文件**：使用读取工具尝试提取文本。如果无法提取或内容为空，改为记录文件元信息（文件名、页数）在 sources 页面中。
  ```

- [ ] **Step 2: 替换为简化版本**

  步骤0完成后，所有进入步骤1的文件均已确保是 `.md` 格式。将步骤1改为：

  ```markdown
  ### 步骤 1：读取源文件

  此时文件已确保为 `.md` 格式（原生 `.md` 或经步骤0转换的结果）。使用读取工具完整读取文件内容。
  ```

- [ ] **Step 3: 提交**

  ```bash
  git add .claude/skills/ingest/SKILL.md
  git commit -m "feat(ingest): 简化步骤1，PDF分支已由步骤0预处理接管"
  ```

---

## Task 4：更新步骤6归档逻辑，同时归档转换产生的中间 .md

**Files:**
- Modify: `.claude/skills/ingest/SKILL.md`（`### 步骤 6：归档源文件` 节）

- [ ] **Step 1: 找到当前步骤6内容**

  当前步骤6为：
  ```markdown
  ### 步骤 6：归档源文件

  在确认以下全部完成后，将源文件移动到 `raw/09-archive/`目录：
  - sources 页面已创建
  - 实体/概念页面已创建或更新
  - index.md 已更新
  - log.md 已更新

  **绝对禁止修改源文件内部的文字。**
  ```

- [ ] **Step 2: 替换为新版本，增加中间文件归档逻辑**

  ```markdown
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
  ```

- [ ] **Step 3: 提交**

  ```bash
  git add .claude/skills/ingest/SKILL.md
  git commit -m "feat(ingest): 步骤6同时归档转换产生的中间.md文件"
  ```

---

## Task 5：冒烟测试 — 用真实文件验证端到端流程

**Files:**
- Test: 使用项目中已有的或临时放入 `raw/02-papers/` 的非 `.md` 文件

- [ ] **Step 1: 准备测试文件**

  找一个小型 PDF 文件（< 5MB）放入 `raw/02-papers/`，或使用已有文件。

  验证文件确实存在：
  ```bash
  ls raw/02-papers/
  ```
  预期：看到目标文件。

- [ ] **Step 2: 触发 ingest 并观察步骤0行为**

  在对话中执行 `/ingest raw/02-papers/<文件名>.pdf`

  预期输出（步骤0）：
  ```
  转换完成：raw/02-papers/<文件名>.pdf → raw/02-papers/<文件名>.md
  行数：N 行 | 大小：X KB
  是否继续 ingest？[Y/N]
  ```
  若出现格式警告，核查是否符合检查逻辑。

- [ ] **Step 3: 输入 Y，验证后续六步流程正常执行**

  预期：
  - `wiki/sources/摘要-<slug>.md` 已创建
  - `wiki/index.md` 已更新
  - `wiki/log.md` 已追加日志
  - `raw/09-archive/` 中同时存在原 `.pdf` 和中间 `.md`

  ```bash
  ls raw/09-archive/
  ls wiki/sources/
  ```

- [ ] **Step 4: 验证原 raw/ 目录已清空该文件**

  ```bash
  ls raw/02-papers/
  ```
  预期：原文件和中间 `.md` 均已移走。

- [ ] **Step 5: 提交测试结果说明（可选，在 log.md 中已有记录，无需额外提交）**

---

## 自查清单（执行前确认）

- [ ] 步骤0覆盖了所有分支：`.md` 直通、支持格式转换、不支持格式跳过
- [ ] 质量检查的三档阈值（空、<10行、大小/行数比）均在步骤0中有明确描述
- [ ] 步骤1已去除 PDF 特殊分支，逻辑不重叠
- [ ] 步骤6归档同时处理原文件和中间 `.md`
- [ ] `_converted_md_path` 概念在步骤0定义、步骤6使用，命名一致
