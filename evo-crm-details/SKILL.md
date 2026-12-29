---
name: evo-crm-details
description: "只要涉及 EVO / EVO CRM 的详情页设计、详情页业务组件、客户/商机/订单/合同详情页卡片（包括画 Figma 设计稿、改稿、选卡、评审、状态补全或前端实现），以及提到 EVO 详情页组件、组件汇总整理、详情页卡片规范或来源节点 3330:42007 时，默认必须优先调用本 skill，按 EVO CRM「详情页业务组件」Figma 组件库规范选卡、复用组件与落稿。仅在与 EVO 无关的普通页面或其他独立设计体系任务中不套用。"
---

# EVO CRM 详情页组件库

以用户指定的交付物为准。选型时直接给出组件短名、选用理由、标准尺寸和原卡链接。设计、改稿或开发时，完成对应的可编辑设计或前端实现，并做视觉与口径验收。原稿在 [EVO Crm · 详情页业务组件（组件汇总整理）](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-42007)，共 **15 大分类、62 张组件卡片**（56 个主 `COMPONENT` + 6 个高密度档案与关联图谱 `FRAME`），默认卡宽 **608 px**、最小高度 **62 px**、横向槽宽 **8 px**。

## 从业务需求找到原卡

按 [组件选型索引](references/index.md) 匹配，或用下方离线工具检索。优先采用用户点名的卡片；检索仅提供候选，按信息密度、交互意图和业务上下文做最终选择。

- **摘要与信息**：默认折叠入口用 62 px 最小高度条（`strip-quote` / `strip-activity` / `strip-customer`）；长字段逐行核对用 `info-single`，常规属性用 `info-double`，人物摘要+字段用 `info-grouped`，24 项完整客户档案用 `profile-archive`。
- **指标、列表与表格**：单指标环比用 `metric-single`，多方案并排比用 `metric-multi`，金额目标进度用 `metric-target`；团队用 `list-members`，资料用 `list-files`，竞品用 `list-compare`；报价明细用 `table-detail`，分组小计用 `table-grouped`，BOM 层级用 `table-tree`。
- **时间、流程与任务**：沟通留痕用 `timeline-comm`，关键事件流用 `timeline-feed`，审计变更用 `timeline-audit`；线性阶段用 `progress-stages`，日期节点用 `progress-milestones`，分期回款用 `progress-installments`；待办用 `task-todo`，审批用 `task-approval`，高危阻塞处置用 `task-risk`。
- **图表、洞察与专业业务**：详情页轻量趋势/构成/赢率评估用 `chart-trend` / `chart-share` / `chart-assess`（需要完整经营看板与复杂分析图时协同调用 `evo-crm-charts`）；AI 建议/判断/预警用 `ai-followup` / `ai-judgment` / `ai-alert`（必须展示「依据」来源）；3D 交付/工段/地图/预览/版本对比/单据跳转见 `biz-*`；高频主视角工作卡见 `composite-*`。
- **关系结构与关联图谱**：紧凑决策链/集团股权/单据上下游用 `rel-decision` / `rel-group` / `rel-upstream`；全量客户关联图谱从 5 套 `608 × 480` 方案中择优：日常最全易读选 `graph-flat`，四域体量+主链路选 `graph-hex-iso`，高质感白瓷立体选 `graph-porcelain`，三环层级+占比图例选 `graph-radial`，旗舰/汇报大屏选 `graph-liquid-3d`。
- **12 种边界状态**：严格区分 `state-loading`（骨架屏）、`state-empty`（首次无数据）、`state-no-match`（筛选无结果，必须给「清除筛选」）、`state-error`（加载失败）、`state-no-permission`（无权查看，严禁泄露任何敏感值）、`state-first-use`、`state-anomaly`、`state-editing`、`state-submitting`、`state-success`、`state-ai-unavailable`（AI 降级但保留原始业务记录入口）。

## 取用模板

以下路径相对于本技能目录。在其他工作目录中请使用脚本的绝对路径运行。脚本仅使用 Python 3 标准库，离线只读，无网络访问。每次只查看当前任务需要的卡片与图层。

```sh
python3 scripts/evo.py find 审批决策
python3 scripts/evo.py show profile-archive
python3 scripts/evo.py section 13
python3 scripts/evo.py states
python3 scripts/evo.py layers table-detail --depth 1
python3 scripts/evo.py layers info-double --texts
python3 scripts/evo.py grid 1840 --cols 3
python3 scripts/evo.py tokens primary
```

`show` 接受短名、中文名、别名、原卡节点 ID 或 Figma 链接，返回 `previewPath` 离线预览图、`parts` 结构分区、`fields` 数据口径、`visual` 视觉特征、`check` 验收要点与 `layers` 图层快照路径。无 Python 环境时可直接查阅 [catalog.json](references/catalog.json) 与 `assets/previews/`。

## 复用与适配

1. **Figma 落稿**　先读 [Figma 复用指南](references/figma.md)。第 01–14 组为可实例化 `COMPONENT`（同文件优先创建实例并在目标位置复写文字/状态），第 15 组 6 张卡片为可编辑 `FRAME`（同文件复制副本并保留源库）。透明 Auto Layout 包装容器务必设置 `fills: []`；严禁使用 Unicode 字符伪造图标，统一复用矢量图标。
2. **布局与前端实现**　按 [设计规范](references/design.md) 落实 608 px 默认宽度、8 px 槽宽、18 px 卡片圆角（62 px 摘要条为 16 px）、`PingFang SC` 字阶与语义色。前端按需取用 [Web 变量与基础样式](assets/evo-detail.css) 及 [变量映射表](references/tokens.json)。原卡中的 AI 推演、筛选、编辑与地图为设计示意，工程落地时需另行绑定真实接口、权限与交互状态机。
3. **替换业务数据**　原稿中的「岚屿精密」「沪盛智能」「澄岳新能源」及人员、金额、日期均为虚构示例。替换数据时同步校验小计与合计、分期比例之和、状态胶囊颜色与数量角标，避免账实不符或文案截断。
4. **交付验收**　逐卡核对尺寸对齐、文字折行/溢出、图标完整、状态语义区分、关联图谱等比缩放（不得拉伸等轴测角或正圆半弧）以及原稿未被意外修改。交付时列出所选组件短名、适配改动与目标节点链接或产出文件路径。
