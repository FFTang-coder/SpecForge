# SpecForge

面向 AI 编程的**文档驱动开发工作流**：用 13 个 Skill 把"模糊想法"逐步变成"可验证的代码"，核心是 **AC（验收标准）贯穿全链路 + TDD 编码**。

> Fork 自 [MingYuePop/SpecForge](https://github.com/MingYuePop/SpecForge)，仅保留 V3 并整理；完整方法论长文见 [`docs/README-完整版.md`](docs/README-完整版.md)，V3 发布说明见 [`docs/V3发布说明.md`](docs/V3发布说明.md)。

---

## 快速开始

1. 克隆仓库：`git clone https://github.com/FFTang-coder/SpecForge.git`
2. 安装 Skill：把 `skills/` 下的每个目录复制或软链到所用 Agent 的 Skill 目录（如 Claude Code 的 `~/.claude/skills/<skill-name>/`，或目标项目的 `.claude/skills/`）
3. 初始化目标项目：把 `specs/`（`GUARDRAILS.md`、`PROJECT-CONTEXT.md`、`INDEX.md`）复制到目标项目根目录
4. 按工作流使用：项目级 7 步走一遍 → 功能级 4 步循环开发 → 变更用 `feature-evolution`，bug 用 `bugfix-workflow`

```text
.
├── README.md                    # 本文件：Skill 主要功能速览
├── skills/                      # 13 个 Skill（每个含 SKILL.md + assets 模板）
├── specs/                       # 全局约束与索引模板（复制到目标项目的 specs/）
├── docs/                        # 完整版方法论、V3 发布说明
├── scripts/validate_skills.py   # Skill 结构校验脚本
├── .github/workflows/validate.yml
├── CHANGELOG.md
└── LICENSE
```

---

## Skills 一览

13 个 Skill 分三层：**项目级**启动时用一次，**功能级**每个功能循环使用，**通用**随时可用。

### 项目级（7 个）

| Skill | 主要功能 | 主要产出 |
| --- | --- | --- |
| `project-requirements-clarification` | 项目启动时，用苏格拉底式提问澄清核心价值、目标用户和关键约束；不直接生成文件 | 标准化项目描述文本 |
| `project-product-overview` | 把碎片化描述整理成产品概述：愿景、核心价值、核心板块、用户场景、验收标准与项目边界 | `specs/产品概述.md` |
| `project-tech-stack` | 按项目约束推荐最合适（而非最热门）的 1–2 套技术组合，并用场景化提问确认 | `specs/技术栈.md` |
| `project-structure` | 基于技术栈与核心业务设计高内聚低耦合的目录结构、模块划分与放置规则 | `specs/项目结构.md` |
| `project-dev-standards` | 制定 15 类可执行开发规范：代码风格、Lint、命名、框架规范、Git 工作流、测试、安全、AI 协作协议等 | `specs/开发规范.md` |
| `project-roadmap-planning` | 分析模块依赖，规划 MVP → 完整版 → 增强版里程碑、开发顺序与模块提示词 | `specs/开发路线图.md` |
| `project-initialization` | 检查环境并初始化 Git、按目录树创建骨架、生成 `.gitignore` / `README` / `.env.example` | 项目骨架 + `docs/开发记录/初始化记录.md` |

### 功能级（5 个，V3 重做核心）

| Skill | 主要功能 | 主要产出 |
| --- | --- | --- |
| `feature-requirements-clarification` | **产品搭档**。围绕场景与用户、核心流程、边界异常、业务规则、范围五个维度自然对话，产出 Given-When-Then 格式的 AC | `specs/features/[功能名].md` |
| `feature-tech-design` | **技术搭档**。从 AC 反推数据模型、API 契约、核心逻辑与异常处理，逐个设计点标注 `→ AC-XXX` 并汇总覆盖情况 | `specs/features/{功能名}_技术方案.md` |
| `feature-task-planning` | **技术主管**。按用户行为做垂直切片，拆成 30 分钟–2 小时的原子任务，写明可直接转测试的验证标准与通俗解释 | `specs/features/{功能名}_任务规划.md` |
| `feature-implementation` | **TDD 开发者**。按 RED → GREEN → REFACTOR 执行任务，再做验收测试（UI 用浏览器自动化截图留档），输出阶段报告 | 代码 + 测试 + `docs/开发记录/{功能名}_阶段{N}_完成报告.md` |
| `feature-evolution` | **产品架构师**。评估变更对需求/技术/代码/任务的影响，就地增量更新文档并生成含回归验证的 CR 任务；影响超过 70% 时建议重做 | `specs/features/{功能名}_变更任务_{CR序号}.md` |

### 通用（1 个）

| Skill | 主要功能 | 主要产出 |
| --- | --- | --- |
| `bugfix-workflow` | 先判断是 bug 还是需求变更；简单问题快速修复；复杂问题按"复现 → 定位根因 → 最小修复 → 验证 → 报告"执行 | 修复代码 + `docs/BUG修复文档/YYYYMMDD-HHMM-问题简述.md` |

---

## 工作流

```text
项目级（启动一次）
  需求澄清 → 产品概述 → 技术栈 → 项目结构 → 开发规范 → 路线图 → 项目初始化
        │
        ▼
功能级（每个功能循环）
  需求澄清(AC) → 技术方案(映射 AC) → 任务规划(验证标准对应 AC) → 编码实现(TDD 验证 AC) → 阶段报告
        │
        ├─ 需求变更 → feature-evolution → 回到编码实现
        └─ 遇到 bug → bugfix-workflow
```

## 全局约束（`specs/`）

| 文件 | 作用 |
| --- | --- |
| `GUARDRAILS.md` | 边界守卫：只做当前阶段的事，越界请求先拦截并引导回当前职责 |
| `PROJECT-CONTEXT.md` | 项目上下文协议：执行 Skill 前先读 `specs/INDEX.md` 和相关项目/功能文档 |
| `INDEX.md` | 文档索引模板：快速定位项目级与各功能文档 |

## 校验与维护

```bash
python3 scripts/validate_skills.py   # 校验 13 个 Skill 的结构、frontmatter、模板与路径引用
```

变更记录见 [`CHANGELOG.md`](CHANGELOG.md)。