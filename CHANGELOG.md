# Changelog

## 2026-12-17

### 结构调整
- 删除 `V1/`、`V2/`，仅保留 V3 内容；原 `V3/` 目录提升为仓库根目录
- `skills/feature/*`、`skills/project/*` 拉平为 `skills/<skill-name>/`，适配通用 Skill 发现约定
- 发布说明迁移至 `docs/V3发布说明.md`
- 清理 `.gitignore` 中旧版本相关条目
- 新增 `LICENSE`（MIT）、`CHANGELOG.md`、`scripts/validate_skills.py` 与 `.github/workflows/validate.yml`

### 一致性与正确性修复
- `project-dev-standards`：`spec/` 统一为 `specs/`；修正对 `技术栈选型.md` → `技术栈.md`、`项目目录结构.md` → `项目结构.md` 的引用；删除不存在的 `API设计规范.md`、`数据模型设计.md` 依赖
- 删除所有指向不存在产物的引用：阶段报告模板中的 `docs/验收清单/`、任务规划规则中的"验证计划"、路线图中的 `初始化计划.md`（改为 `docs/开发记录/初始化记录.md`）
- `feature-implementation`：修正步骤编号（1-4,6 → 1-5）；"两个阶段"改为"两项检查"
- README 任务规划示例由"后端/前端"水平切片改为用户行为垂直切片
- 解绑特定工具：Playwright MCP / Supabase MCP / Task 工具改为能力要求 + 可替换工具说明

### 项目级 Skill 与全局约束重写
- 7 个项目级 Skill 从"Meta-Prompt 操作手册"改为 V3 的"角色设定"风格，并补齐 `specs/GUARDRAILS.md` 引用
- 删除损坏的 `[specs/xxx.md](specs/xxx.md)` 相对链接，改为目标项目路径描述
- 精简 `specs/PROJECT-CONTEXT.md`（92 行 → 约 25 行），移除情绪施压与未经证实的引用
- 重写 `specs/GUARDRAILS.md` 为原则式边界（去掉固定拦截话术），并在 5 个功能级 Skill 与 `bugfix-workflow` 中接入
- 新增 `specs/INDEX.md` 文档索引模板，缓解全量读取 `specs/` 带来的上下文膨胀