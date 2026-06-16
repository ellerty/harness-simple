# AGENTS.md

本文件是代码智能体的入口地图。保持短小，只写必须遵守的规则和文档路由；详细背景放到 `HARNESS.md`、`ARCHITECTURE.md` 或 `docs/`。

## 开始前

1. 先读本文件，再读 `HARNESS.md` 和 `ARCHITECTURE.md`。
2. 检查 `docs/exec-plans/active/` 是否已有当前任务计划。
3. 先盘点项目真实状态，再行动；不要根据模板假设技术栈、架构或测试命令。
4. 任何实现前的计划都要包含文档影响、harness 影响、测试验证、已有项目兼容性。

## 空白项目

- 先明确项目目标、目标用户、技术栈、运行方式和最小可交付范围。
- 先更新 `ARCHITECTURE.md` 和执行计划，再开始创建业务代码。
- 如果新增构建、测试、部署或生成命令，同步记录到 `HARNESS.md` 或对应 docs 文件。

## 已有项目

- 先盘点现有文件、技术栈、入口、测试命令、CI、文档和团队约定。
- 根据盘点结果更新 harness 文件，让它们描述真实项目状态。
- 不覆盖已有有效规范；若已有规则与本模板冲突，保留项目规则，并在 `HARNESS.md` 说明取舍。
- 对已有源码做改动时，优先延续项目原有模式，不因为接入 harness 而重构无关代码。

## 活文档规则

辅助文件必须随项目演进更新，而不是停留在初始化版本。每次涉及以下内容时，都要评估并同步更新相关文档：

- 架构、模块边界、依赖方向。
- API、数据结构、配置、环境变量。
- 测试方式、构建流程、部署流程、CI。
- 业务规则、用户流程、关键限制。

如果确认不需要更新文档，要在执行计划或交付说明中写明原因。

## 常用命令

```bash
python3 scripts/harness_check.py
```

新增项目专属命令后，把它们记录到 `HARNESS.md`。

## 文档路由

- 产品需求：`docs/product-specs/`
- 设计和决策：`docs/design-docs/`
- 开发计划：`docs/exec-plans/active/`
- 完成记录：`docs/exec-plans/completed/`
- 质量、复盘、技术债：`docs/quality/`
- 外部资料：`docs/references/`
- 生成内容：`docs/generated/`
