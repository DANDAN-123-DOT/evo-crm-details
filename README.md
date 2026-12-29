# EVO CRM 详情页组件库

用 `$evo-crm-details`（或直接提及「EVO 详情页组件」）在 Antigravity、Codex、Claude Code、Cursor 等 Agent 中选用详情页卡片、补全 12 种边界状态、复用 Figma 原稿或生成前端代码。库内完整收录 **15 大分类、62 张组件卡片**（56 个可实例化 `COMPONENT` + 6 个高密度基础档案与关联图谱 `FRAME`），默认卡宽 **608 px**、最小高度 **62 px**、横向槽宽 **8 px**，附 34 项 Figma / Web / iOS 变量对照与离线预览、图层快照。

[下载技能包](evo-crm-details.zip) · [离线选卡目录](EVO-CRM-Details.html) · [按场景选卡](evo-crm-details/references/index.md) · [设计规范](evo-crm-details/references/design.md) · [Figma 原稿](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-42007)

| 基础档案（608 × 480） | 极简扁平知识图谱（608 × 480） | 3D 光学液态沙盘（608 × 480） |
| :---: | :---: | :---: |
| ![基础档案](evo-crm-details/assets/previews/profile-archive.png) | ![极简扁平知识图谱](evo-crm-details/assets/previews/graph-flat.png) | ![3D 光学液态沙盘](evo-crm-details/assets/previews/graph-liquid-3d.png) |

## 安装

### 方式一：通过 `skills` CLI 一键安装（推荐，支持 Antigravity / Claude Code / Codex / Cursor）

```bash
npx skills add https://github.com/DANDAN-123-DOT/evo-crm-details --skill evo-crm-details
```

如需全局安装到所有项目：

```bash
npx skills add https://github.com/DANDAN-123-DOT/evo-crm-details --skill evo-crm-details -g
```

### 方式二：下载压缩包离线安装

1. 打开 [evo-crm-details.zip](evo-crm-details.zip)，在 GitHub 文件页选择 **Download raw file** 下载。
2. 解压后，将包含 `SKILL.md` 的整个 `evo-crm-details` 文件夹放入对应 Agent 的技能目录：
   - **Antigravity**：`~/.gemini/config/skills/`（全局）或项目 `.agents/skills/`
   - **Codex / Claude Code / 通用 Agent Skills**：`~/.agents/skills/` 或项目 `.agents/skills/`
3. 新建对话，输入 `$evo-crm-details` 或「按 EVO 详情页组件规范……」即可自动触发。

## 离线选卡并生成调用语句

下载 [EVO-CRM-Details.html](EVO-CRM-Details.html) 后直接用浏览器打开（无需启动任何服务）。支持按 15 大分类筛选、关键词/节点 ID 搜索、点击查看所需字段与验收要点；勾选需要的卡片后点击 **「生成调用语句」**，即可一键复制发给 AI Agent 落稿或开发。

试试下面的请求：

```text
用 $evo-crm-details 为「客户详情页」排一个净宽 1840 px 的三列布局：左列放基础档案（profile-archive）与关键物料（container-basic），中列放互动快捷录入与时间轴（composite-activity）与阶段步骤（progress-stages），右列放关联图谱（graph-flat）与 AI 推进建议（ai-followup）。先输出选卡清单、宽高与所需字段。
```

```text
用 $evo-crm-details 帮我给「报价明细表（table-detail）」补齐加载中、暂无数据、筛选无结果、无查看权限 4 种边界状态的前端实现，严格遵循 EVO 语义色与 148 px 状态卡规范。
```

```text
用 $evo-crm-details 对比 5 套关联图谱方案（graph-flat / graph-hex-iso / graph-porcelain / graph-radial / graph-liquid-3d），根据「大客户销售日常高频跟进」场景推荐最合适的一套，并给出需要绑定的真实业务实体字段。
```

## 收录范围（15 分类 · 62 张卡片）

| 编号 | 分类 | 数量 | 标准尺寸（宽 × 高 px） |
| --- | --- | :---: | --- |
| 01 | 通用容器（基础展示 / 带操作栏 / 3 种最小高度摘要条） | 5 | `608 × 232` / `608 × 62` |
| 02 | 信息描述（单列字段 / 双列字段 / 分组字段） | 3 | `608 × 244` |
| 03 | 指标统计（单指标与趋势 / 多指标并列 / 目标达成） | 3 | `608 × 172` |
| 04 | 数据列表（成员列表 / 文件列表 / 对比表格） | 3 | `608 × 264` |
| 05 | 数据表格（明细表 / 分组表 / 树形表） | 3 | `608 × 300` |
| 06 | 时间记录（沟通时间轴 / 业务动态 / 操作日志） | 3 | `608 × 272` |
| 07 | 进度流程（阶段步骤 / 日期里程碑 / 分期进度） | 3 | `608 × 180` |
| 08 | 分析图表（趋势分析 / 占比构成 / 多维评估） | 3 | `608 × 264` |
| 09 | 关系结构（决策关系 / 集团层级 / 上下游关联） | 3 | `608 × 284` |
| 10 | 任务处理（待办清单 / 审批决策 / 风险处理） | 3 | `608 × 300` |
| 11 | 智能洞察（跟进建议 / 经营判断 / 风险预警） | 3 | `608 × 162` |
| 12 | 专业业务组件（交付沙盘 / 工段详情 / 客户地图 / 附件预览 / 字段变更对比 / 关联单据） | 6 | `608 × 386` / `608 × 300` |
| 13 | 组件状态（正常 / 加载中 / 暂无数据 / 筛选无结果 / 加载失败 / 无查看权限 / 首次使用 / 数据异常 / 编辑中 / 提交中 / 操作成功 / AI 暂不可用） | 12 | `608 × 148` |
| 14 | 复合业务卡片（快捷录入与互动记录 / 经营指标与分期回款 / 回款进度与增购清单） | 3 | `608 × 368` |
| 15 | 基础档案与关联图谱（三列 24 项基础档案 + 5 套高表现力关联图谱方案） | 6 | `608 × 480` |

## 本地离线查询

在仓库根目录执行，仅依赖 Python 3 标准库、完全离线只读：

```bash
python3 evo-crm-details/scripts/evo.py find 关联图谱
python3 evo-crm-details/scripts/evo.py show profile-archive
python3 evo-crm-details/scripts/evo.py section 13
python3 evo-crm-details/scripts/evo.py states
python3 evo-crm-details/scripts/evo.py layers table-detail --depth 1
python3 evo-crm-details/scripts/evo.py layers info-double --texts
python3 evo-crm-details/scripts/evo.py grid 1840 --cols 3
python3 evo-crm-details/scripts/evo.py tokens primary
```

## 复用边界

- [技能入口](evo-crm-details/SKILL.md)、[设计规范](evo-crm-details/references/design.md) 与 [Figma 复用指南](evo-crm-details/references/figma.md) 提取自 `2026-12-29` 的 `EVO Crm` 画板快照；卡内企业名、人员、金额与日期均为虚构示例。
- 选卡、查看预览、查阅图层与变量完全支持离线运行；线上落稿至原 Figma 文件需具备对应的 Figma 文件权限与已连接的 Figma MCP（如 Figwright 或官方 Figma MCP），GitHub 公开访问权限与 Figma 文件权限彼此独立。
- 涉及复杂经营分析看板与 64 栏多图联排时，建议与配套技能 [`evo-crm-charts`](https://github.com/DANDAN-123-DOT/evo-crm-charts) 协同使用。
