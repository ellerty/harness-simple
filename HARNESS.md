# Harness Guide

Harness 是项目的工程支撑层。它不替代业务代码，也不强行规定技术栈；它负责让项目目标、当前架构、执行计划、质量记录和智能体规则保持可读、可查、可更新。

## Operating model

- `AGENTS.md` 是入口地图，保持短小。
- `ARCHITECTURE.md` 记录当前架构事实。
- `docs/exec-plans/` 记录任务如何被拆解、验证和收尾。
- `docs/product-specs/` 记录需求和产品行为。
- `docs/design-docs/` 记录设计方案和架构决策。
- `docs/quality/` 记录质量复盘、技术债和验证结果。

## Blank project setup

空白项目应先建立上下文，再开始写业务代码：

1. 在 `README.md` 写清项目目标和运行方式。
2. 在 `ARCHITECTURE.md` 写出初始架构草案。
3. 复制 `docs/exec-plans/active/000-template.md` 创建第一个执行计划。
4. 明确测试、构建、部署命令后，记录到本文件和 `AGENTS.md`。
5. 运行 `python3 scripts/harness_check.py`。

## Existing project setup

已有项目接入 harness 时，先盘点，再更新：

1. 识别项目语言、框架、包管理器、入口文件、测试命令、CI 和部署方式。
2. 识别已有文档、团队约定、代码风格和质量规则。
3. 更新 `AGENTS.md`、`ARCHITECTURE.md` 和本文件，让它们描述真实项目状态。
4. 将重要外部资料或旧文档索引到 `docs/references/`，不要盲目复制全部内容。
5. 保留已有有效规范；如果与本模板冲突，在本文件记录最终采用的规则。

## Living documentation

辅助文件必须随着项目更新。以下变更需要评估文档影响：

- 架构、模块边界、依赖方向。
- API、数据结构、配置、环境变量。
- 测试、构建、部署、CI。
- 用户流程、业务规则、权限、安全或兼容性。

若无需更新文档，应在执行计划或交付说明中写明原因。

## Plan lifecycle

1. 在 `docs/exec-plans/active/` 创建计划。
2. 实现期间持续更新状态、风险和验证结果。
3. 完成后，把计划移动到 `docs/exec-plans/completed/`，补充最终结果和遗留事项。

每个执行计划必须包含：

- `Documentation impact`
- `Harness impact`
- `Tests/verification`
- `Existing project compatibility`

## Quality gate

本模板默认只提供轻量检查：

```bash
python3 scripts/harness_check.py
```

项目可以在 `harness.config.json` 中调整必需文件、必需目录、`AGENTS.md` 最大行数和执行计划必需章节。
