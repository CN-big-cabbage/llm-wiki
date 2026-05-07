# Wiki 操作日志

---

## [2026-05-06] ingest | 自考英语二作文备考秘籍 PDF 摄入（OCR 处理）
- **来源**: raw/01-articles/作文（自考英语二作文备考秘籍）.pdf（扫描件 PDF，经 tesseract OCR 提取，29页/35057字符）
- **变更**: 新增 [[摘要-自考英语二作文备考秘籍]]、[[自考英语二]]、[[英语作文模板]]、[[万能句子]]；更新 [[index.md]]
- **冲突**: 无
- **归档**: 作文（自考英语二作文备考秘籍）.pdf + 作文（自考英语二作文备考秘籍）.md → raw/09-archive/

---

## [2026-05-06] ingest | smoke-test.html 摄入（HTML→已有.md，冲突测试分支B）
- **来源**: raw/01-articles/smoke-test.html（已有同名 .md，选择 B 直接使用）
- **变更**: 新增 [[摘要-smoke-test]]、[[Prompt_Engineering]]、[[Chain_of_Thought]]、[[Few_Shot_Prompting]]、[[ReAct]]、[[Jason_Wei]]；更新 [[index.md]]
- **冲突**: 无知识冲突
- **归档**: smoke-test.html → raw/09-archive/（smoke-test.md 作为独立 .md 文件另行处理）

---

## [2026-05-06] ingest | 日志易产品白皮书摄入
- **来源**: raw/01-articles/日志易bannerbook.pdf（PDF → .md 经 markitdown 转换，270行/20KB）
- **变更**: 新增 [[摘要-日志易bannerbook]]、[[日志易]]；更新 [[index.md]]
- **冲突**: 无
- **归档**: 日志易bannerbook.pdf + 日志易bannerbook.md → raw/09-archive/

---

## [2026-05-06] ingest | AIOps 试听课 PDF 摄入（markitdown 预处理测试）
- **来源**: raw/01-articles/AIOps 试听课.pdf（PDF → .md 经 markitdown 转换，672行/22KB）
- **变更**: 新增 [[摘要-aiops-试听课]]、[[AIOps]]、[[DevOps]]、[[精益]]、[[敏捷开发]]；更新 [[index.md]]
- **冲突**: 无
- **归档**: AIOps 试听课.pdf + AIOps 试听课.md → raw/09-archive/

---

## [2026-05-05] lint | 知识库健康巡检与清理

### 问题发现
- index.md 注册了 36+ 条目，但实际仅存 1 个页面文件
- sources/、entities/、concepts/ 目录为空（之前 ingest 创建的页面已丢失）
- langchain-vs-llamaindex.md 中存在 9 个死链
- log.md 被重置

### 修复操作
1. **清理 index.md**：移除所有无文件的注册条目，仅保留实际存在的内容
2. **修复死链**：langchain-vs-llamaindex.md 中 9 个 [[双链]] 改为纯文本，待页面创建后恢复
3. **重建 log.md**：补充操作日志

### 统计
- 修复前：36+ 注册条目，仅 1 个文件存在，29 个死链
- 修复后：1 注册条目，1 文件存在，0 死链
- 待处理：raw/ 目录下 14 个英语自考文件待重新 ingest

---

## [2026-05-06] query | 查询英语作文模板
- **输出**: [[英语作文模板]]、[[万能句子]]、[[摘要-自考英语二作文备考秘籍]]

---