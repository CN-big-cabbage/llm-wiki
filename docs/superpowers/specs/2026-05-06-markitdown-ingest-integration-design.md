# Markitdown × Ingest 集成设计

**日期：** 2026-05-06  
**状态：** 已批准  
**作者：** pangxubin

---

## 背景与目标

现有 `ingest` 技能仅能处理 `.md` 和 `.pdf` 文件（PDF 支持有限）。用户日常需要摄入混合格式资料（PDF、Word、PPT、Excel、HTML、图片等），markitdown 工具可将这些格式转换为 Markdown。

**目标：** 扩展现有 `ingest` 技能，在原流程前插入一个"预处理门"，自动调用 markitdown 转换非 Markdown 文件，检查质量后无缝继续原 ingest 流程，用户体验零变化。

---

## 整体流程架构

```
用户执行 /ingest 或 /ingest <path>
         ↓
    扫描待处理文件列表（排除 raw/09-archive/）
         ↓
┌── 对每个文件 ──────────────────────────────────────┐
│  是 .md 文件? ──是──→ 直接进入原 ingest 六步流程   │
│       ↓ 否                                          │
│  是支持格式? ──否──→ 跳过 + 警告用户               │
│       ↓ 是                                          │
│  同名 .md 已存在? ──是──→ 询问：覆盖/跳过/放弃     │
│       ↓ 否（或选择覆盖）                            │
│  调用 markitdown 转换 → 生成同名 .md               │
│  (原文件保留不动，.md 新增到同一 raw/ 子目录)       │
│       ↓                                             │
│  质量检查 → 有问题? ──是──→ 暂停 + 报告给用户      │
│       ↓ 通过                                        │
│  继续原 ingest 六步流程（读取转换后 .md → ... → 归档）│
│  归档时：原文件 + 转换产生的 .md 一起移入 09-archive│
└────────────────────────────────────────────────────┘
```

**支持的转换格式：**
`.pdf`, `.docx`, `.pptx`, `.xlsx`, `.html`, `.csv`, `.json`, `.xml`, `.epub`, `.zip`, `.png`, `.jpg`, `.jpeg`

---

## 质量检查逻辑

### 内容完整性检查（核心，必须通过才能继续）

| 情况 | 判定 | 处理方式 |
|------|------|----------|
| 转换后 `.md` 为空（0 行） | 致命错误 | 暂停，报告失败，询问是否跳过 |
| 行数 < 10 行 | 高度可疑 | 暂停，展示内容让用户确认 |
| 行数相对文件大小异常少（如 1MB 文件仅 20 行） | 可疑 | 警告，用户可选择继续 |
| 正常 | 通过 | 自动继续 |

### 格式问题检查（提醒但不阻断）

检测以下情况并在报告中标注：
- 出现大量 `?` 或 `□`（乱码信号）
- 全文无任何 `#` 开头的行（标题层级完全缺失）
- 疑似截断（最后一行处于句子中间）

### 报告格式示例

```
转换完成：raw/02-papers/paper.pdf → raw/02-papers/paper.md
行数：342 行 | 大小：18KB
警告：检测到可能的格式问题 — 全文无标题层级（无 # 开头的行）
是否继续 ingest？[Y/N]
```

---

## Markitdown 调用规范

**调用命令：**

```bash
conda run -n markitdown markitdown <源文件路径> -o <输出路径>
```

**示例：**

```bash
conda run -n markitdown markitdown raw/02-papers/google-whitepaper.pdf -o raw/02-papers/google-whitepaper.md
```

**文件命名规则：**

转换后的 `.md` 与源文件同名，仅替换扩展名，存放于同一 `raw/` 子目录：

```
raw/02-papers/paper.pdf        → raw/02-papers/paper.md
raw/01-articles/article.docx   → raw/01-articles/article.md
raw/03-transcripts/talk.pptx   → raw/03-transcripts/talk.md
```

---

## 冲突处理

| 场景 | 处理 |
|------|------|
| 目标 `.md` 已存在 | 暂停，询问：A) 覆盖重新转换 / B) 跳过转换直接 ingest / C) 放弃本文件 |
| markitdown 命令执行失败 | 暂停，报告错误信息，询问是否跳过本文件 |
| 新旧知识冲突（原有 ingest 逻辑） | 沿用原有冲突处理流程 |

---

## 归档规则

ingest 六步流程全部完成后：
- 原始源文件（如 `.pdf`、`.docx`）移入 `raw/09-archive/`
- 转换产生的中间 `.md` 文件也一并移入 `raw/09-archive/`
- `wiki/` 中保留最终编译输出，不保留中间产物

---

## 实施范围

- **修改：** `.claude/skills/ingest`（在现有技能文件前插入预处理门逻辑）
- **不修改：** wiki 目录结构、index.md 格式、log.md 格式、归档规则（均沿用现有约定）
- **依赖：** conda 环境 `markitdown` 已安装（用户已确认可用）

---

## 不在本次范围内

- Shell 钩子 / fswatch 自动监听（方案 C，已排除）
- 独立 `/convert` 命令（方案 A，已排除）
- markitdown 环境的安装和配置（已由用户完成）
