# 会议记录：LLM Wiki 知识库搭建讨论

**日期**：2026-05-05  
**参与者**：pangxubin

## 决策记录

1. 选用 Karpathy LLM Wiki 理念作为知识管理框架
2. 使用 Obsidian 作为知识图谱浏览器
3. 使用 Claude Code 作为主要 AI 编译引擎（OpenCode 作为备选）
4. Skills 采用 Claude Code 原生格式（.claude/skills/）

## 目录分工

- raw/ 为只读原始素材层，ingest 完成后归档到 09-archive/
- wiki/ 为 LLM 编译输出层，人类只读
- 所有知识页面必须包含双链，不允许孤岛页面

## 待办事项

- [ ] 测试 ingest skill 是否正常工作
- [ ] 测试 query skill 能否检索到摄入内容
- [ ] 测试 lint 能否检出死链

## 风险点

RAG 和 Agent 是当前摄入的主要知识领域，后续可能与其他资料产生冲突，需关注知识冲突处理流程是否正常触发。
