# 简易 Harness 模板

这是一套轻量、通用、不侵入的项目 harness 模板，用来帮助人和代码智能体在同一个仓库里保持上下文一致。

它适用于两种场景：

- 空白项目初始化：先建立目标、架构草案、执行计划和质量规则，再开始开发。
- 已有项目二次接入：先盘点现有文件、技术栈、测试命令、文档和约定，再更新 harness 文件以反映真实状态。

## 快速开始

1. 阅读 [AGENTS.md](AGENTS.md)，确认智能体入口规则。
2. 阅读 [HARNESS.md](HARNESS.md)，了解工作流和文档维护规则。
3. 更新 [ARCHITECTURE.md](ARCHITECTURE.md)，让它描述当前项目，而不是理想项目。
4. 为新任务复制 [执行计划模板](docs/exec-plans/active/000-template.md) 到 `docs/exec-plans/active/`。
5. 本地运行校验：

```bash
python3 scripts/harness_check.py
```

## 目录概览

- `AGENTS.md`：智能体入口地图，保持短小，只放工作规则和文档路由。
- `HARNESS.md`：harness 工作流、空白/已有项目接入方式、文档更新规则。
- `ARCHITECTURE.md`：当前架构事实，不记录过期愿景。
- `docs/product-specs/`：产品规格和需求说明。
- `docs/design-docs/`：设计文档、架构决策记录。
- `docs/exec-plans/`：执行计划，`active/` 放正在做的计划，`completed/` 放完成后的记录。
- `docs/quality/`：质量复盘、技术债、验证记录。
- `docs/references/`：外部资料、原始需求、重要链接的索引。
- `docs/generated/`：由工具生成的文档，必须说明来源和再生成方式。
- `scripts/harness_check.py`：轻量结构校验。

## 维护原则

辅助文件不是一次性脚手架。任何涉及架构、API、数据结构、测试方式、构建流程、部署流程、业务规则的变更，都要评估是否需要同步更新 `AGENTS.md`、`HARNESS.md`、`ARCHITECTURE.md` 或 `docs/` 下的记录。

如果一次改动不需要更新文档，应在执行计划或交付说明中写明原因。
