# EVO CRM 详情页组件选型索引

[原稿 · 详情页业务组件（组件汇总整理）](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-42007) 含 **15 大分类、62 张组件卡片**（56 个主 `COMPONENT` + 6 个高密度档案与关联图谱 `FRAME`）。名称链接直达原节点；尺寸规范与配色语义见 [设计规范](design.md)，Figma 落稿流程见 [Figma 复用指南](figma.md)。检索时用下表短名运行 `python3 scripts/evo.py show <短名>`。

## 01　通用容器

| 选用场景 | 原稿 | 短名 | 类型 | 尺寸 px |
| --- | --- | --- | --- | --- |
| 在详情页中展示一组带状态标签的常规业务条目，无复杂头部操作。 | [基础展示](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43925) | `container-basic` | `COMPONENT` | 608 × 232 |
| 需要头部标题+数量角标+主次操作按钮，并在卡内集成快捷录入或工具栏。 | [带操作栏](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43926) | `container-action` | `COMPONENT` | 608 × 232 |
| 详情页中作为默认折叠/摘要入口条展示子模块核心状态，点击展开或跳转。 | [最小高度 · 产品方案与报价单](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43927) | `strip-quote` | `COMPONENT` | 608 × 62 |
| 折叠展示历史记录总数及最近一条关键跟进时间，适合次要或可展开模块。 | [最小高度 · 全部商机跟进记录](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43928) | `strip-activity` | `COMPONENT` | 608 × 62 |
| 在商机/订单/合同详情页顶部或侧栏轻量化挂接所属客户及核心评级摘要。 | [最小高度 · 所属客户](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43929) | `strip-customer` | `COMPONENT` | 608 × 62 |

## 02　信息描述

| 选用场景 | 原稿 | 短名 | 类型 | 尺寸 px |
| --- | --- | --- | --- | --- |
| 展示字段值较长（抬头、税号、开户行、地址）且需要逐行核对的资料信息。 | [单列字段](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43930) | `info-single` | `COMPONENT` | 608 × 244 |
| 在紧凑高度内展示 6–10 项中短长度结构化业务属性（负责人、阶段、金额、日期等）。 | [双列字段](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43931) | `info-double` | `COMPONENT` | 608 × 244 |
| 需要「主体摘要头卡 + 下方多列联系/属性字段」的两段式信息结构。 | [分组字段](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43932) | `info-grouped` | `COMPONENT` | 608 × 244 |

## 03　指标统计

| 选用场景 | 原稿 | 短名 | 类型 | 尺寸 px |
| --- | --- | --- | --- | --- |
| 突出展示详情页中单个核心金额或数值及其环比变化与上期基线。 | [单指标与趋势](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43933) | `metric-single` | `COMPONENT` | 608 × 172 |
| 在一张卡内横向并排比较 2–3 个方案、版本或同级核心指标及附带毛利/状态。 | [多指标并列](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43934) | `metric-multi` | `COMPONENT` | 608 × 172 |
| 展示单个金额实绩相对于目标总额的达成进度、百分比及剩余差额。 | [目标达成](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43935) | `metric-target` | `COMPONENT` | 608 × 172 |

## 04　数据列表

| 选用场景 | 原稿 | 短名 | 类型 | 尺寸 px |
| --- | --- | --- | --- | --- |
| 展示项目或商机的内部协同团队、分工角色、当前状态及最新跟进内容。 | [成员列表](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43936) | `list-members` | `COMPONENT` | 608 × 264 |
| 管理详情页挂接的报价单、勘查记录、技术方案等业务文档，支持上传、预览和下载。 | [文件列表](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43937) | `list-files` | `COMPONENT` | 608 × 264 |
| 围绕 3–5 个关键决策维度横向对比我方与竞品的优劣势（周期、报价、精度、资质等）。 | [对比表格](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43938) | `list-compare` | `COMPONENT` | 608 × 264 |

## 05　数据表格

| 选用场景 | 原稿 | 短名 | 类型 | 尺寸 px |
| --- | --- | --- | --- | --- |
| 展示产品报价、订单行项等带数量、单价、小计及底部合计的标准数据明细。 | [明细表](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43922) | `table-detail` | `COMPONENT` | 608 × 300 |
| 按状态或分类对明细行分组（如「已回款 / 待回款」），每组显示分组小计。 | [分组表](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43923) | `table-grouped` | `COMPONENT` | 608 × 300 |
| 展示存在父子从属关系的 BOM 物料、组织或任务层级，并支持展开/收起。 | [树形表](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43924) | `table-tree` | `COMPONENT` | 608 × 300 |

## 06　时间记录

| 选用场景 | 原稿 | 短名 | 类型 | 尺寸 px |
| --- | --- | --- | --- | --- |
| 按时间倒序沉淀电话、现场拜访、邮件附件等客户沟通记录及关联商机。 | [沟通时间轴](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43939) | `timeline-comm` | `COMPONENT` | 608 × 272 |
| 汇总跨角色的关键业务事件流（比价、勘查、预算确认等），偏管理视角速览。 | [业务动态](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43940) | `timeline-feed` | `COMPONENT` | 608 × 272 |
| 高密度记录字段修改、方案版本更新、审批提交等系统操作留痕。 | [操作日志](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43941) | `timeline-audit` | `COMPONENT` | 608 × 272 |

## 07　进度流程

| 选用场景 | 原稿 | 短名 | 类型 | 尺寸 px |
| --- | --- | --- | --- | --- |
| 展示商机/项目在标准线性阶段中的当前位置、停留时长及预计完成节点。 | [阶段步骤](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43942) | `progress-stages` | `COMPONENT` | 608 × 180 |
| 以日历日期为主轴，标明比价、决策、签约、交付等关键时间节点与倒计时。 | [日期里程碑](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43943) | `progress-milestones` | `COMPONENT` | 608 × 180 |
| 展示合同多期回款/交付款项的总体比例及每一期金额、到账/逾期状态。 | [分期进度](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43944) | `progress-installments` | `COMPONENT` | 608 × 180 |

## 08　分析图表

| 选用场景 | 原稿 | 短名 | 类型 | 尺寸 px |
| --- | --- | --- | --- | --- |
| 在详情页中以紧凑高度展示近 6 个月单一指标的月度变化与当月焦点值。 | [趋势分析](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43945) | `chart-trend` | `COMPONENT` | 608 × 264 |
| 展示总额及 3–4 个核心组成部分的金额与占比（如客户名下各在跟商机分布）。 | [占比构成](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43946) | `chart-share` | `COMPONENT` | 608 × 264 |
| 展示综合评分或 AI 预测赢率，并拆解 4 个核心评估维度的分项得分与风险提示。 | [多维评估](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43947) | `chart-assess` | `COMPONENT` | 608 × 264 |

## 09　关系结构

| 选用场景 | 原稿 | 短名 | 类型 | 尺寸 px |
| --- | --- | --- | --- | --- |
| 在详情页中直观梳理客户决策链层级（拍板人 → 影响者/评估者）及态度倾向。 | [决策关系](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43948) | `rel-decision` | `COMPONENT` | 608 × 284 |
| 展示大客户母公司与旗下全资/控股/参股子公司的层级关系及持股比例。 | [集团层级](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43949) | `rel-group` | `COMPONENT` | 608 × 284 |
| 用左中右三段流向图呈现「客户 → 当前商机 → 下游多版本报价/合同」的业务链路。 | [上下游关联](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43950) | `rel-upstream` | `COMPONENT` | 608 × 284 |

## 10　任务处理

| 选用场景 | 原稿 | 短名 | 类型 | 尺寸 px |
| --- | --- | --- | --- | --- |
| 管理围绕当前对象的推进任务，支持按状态筛选、勾选完成与到期提醒。 | [待办清单](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43951) | `task-todo` | `COMPONENT` | 608 × 300 |
| 面向管理者在详情页内直接审阅特批/让价申请的核心影响并一键批准或驳回。 | [审批决策](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43952) | `task-approval` | `COMPONENT` | 608 × 300 |
| 聚焦单一高危阻塞项，呈现阻塞环节、根因说明、量化损失指标及立即处置动作。 | [风险处理](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43953) | `task-risk` | `COMPONENT` | 608 × 300 |

## 11　智能洞察

| 选用场景 | 原稿 | 短名 | 类型 | 尺寸 px |
| --- | --- | --- | --- | --- |
| 基于近期互动与报价，用 AI 一句话点破成交关键并给出可执行的下一步动作。 | [跟进建议](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43954) | `ai-followup` | `COMPONENT` | 608 × 162 |
| 面向销售/经营负责人输出报价、排期、让价等经营权衡结论与核查入口。 | [经营判断](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43955) | `ai-judgment` | `COMPONENT` | 608 × 162 |
| 结合产线工段或供应链数据，实时预警延误风险并测算补救方案成本与收益。 | [风险预警](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43956) | `ai-alert` | `COMPONENT` | 608 × 162 |

## 12　专业业务组件

| 选用场景 | 原稿 | 短名 | 类型 | 尺寸 px |
| --- | --- | --- | --- | --- |
| 以 2.5D 等轴测工段沙盘呈现当前主工段与下一工段的履约进度和阻塞位置。 | [交付沙盘](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43957) | `biz-sandbox` | `COMPONENT` | 608 × 386 |
| 展示单个生产/交付工段的工单编号、负责人、总完成率及各子工序质检进度。 | [工段详情](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43958) | `biz-station` | `COMPONENT` | 608 × 386 |
| 展示客户工厂/办公地理位置，方便销售安排拜访与一键导航。 | [客户地图](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43959) | `biz-map` | `COMPONENT` | 608 × 386 |
| 在详情页中直接预览核心 PDF/方案首页与关键参数摘要，减少频繁下载跳转。 | [附件预览](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43960) | `biz-preview` | `COMPONENT` | 608 × 300 |
| 逐行对比同一对象两个版本（如 V2 已发送 vs V3 草稿）的差异字段及变化幅度。 | [字段变更对比](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43961) | `biz-diff` | `COMPONENT` | 608 × 300 |
| 列表式挂接并快速跳转关联的商机、报价单、合同、审批单等跨模块业务单据。 | [关联单据](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43962) | `biz-docs` | `COMPONENT` | 608 × 300 |

## 13　组件状态

| 选用场景 | 原稿 | 短名 | 类型 | 尺寸 px |
| --- | --- | --- | --- | --- |
| 作为 12 种组件状态的视觉基准对照，展示有完整业务数据时的标准卡片样式。 | [正常](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43963) | `state-normal` | `COMPONENT` | 608 × 148 |
| 数据请求尚未返回时以骨架屏占位，保留卡片标题避免界面闪烁。 | [加载中](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43964) | `state-loading` | `COMPONENT` | 608 × 148 |
| 用户有权查看且请求成功，但该模块尚未录入任何业务数据时使用。 | [暂无数据](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43965) | `state-empty` | `COMPONENT` | 608 × 148 |
| 模块本身有数据，但在当前筛选/时间条件下匹配 0 条时使用。 | [筛选无结果](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43966) | `state-no-match` | `COMPONENT` | 608 × 148 |
| 接口超时、网络断开或服务端报错导致内容加载失败时的容错状态。 | [加载失败](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43967) | `state-error` | `COMPONENT` | 608 × 148 |
| 当前用户无权查看报价成本、毛利等敏感模块时的安全降级状态。 | [无查看权限](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43968) | `state-no-permission` | `COMPONENT` | 608 × 148 |
| 首次进入尚无历史记录的核心工作模块时，提供具体操作建议与模板入口。 | [首次使用](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43969) | `state-first-use` | `COMPONENT` | 608 × 148 |
| 数据校验异常或出现逾期未到账等业务告警时的轻量内联警示卡。 | [数据异常](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43970) | `state-anomaly` | `COMPONENT` | 608 × 148 |
| 用户在详情页卡片内直接修改单个或少量字段，无需跳转独立表单页。 | [编辑中](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43971) | `state-editing` | `COMPONENT` | 608 × 148 |
| 表单保存或审批发起后等待服务端确认的过程态，防止重复点击。 | [提交中](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43972) | `state-submitting` | `COMPONENT` | 608 × 148 |
| 审批发起或关键配置提交完成后的正向结果反馈卡片。 | [操作成功](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43973) | `state-success` | `COMPONENT` | 608 × 148 |
| AI 生成摘要或预测失败/超时时的优雅降级态，强调原始业务数据完整保留。 | [AI 暂不可用](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43974) | `state-ai-unavailable` | `COMPONENT` | 608 × 148 |

## 14　复合业务卡片

| 选用场景 | 原稿 | 短名 | 类型 | 尺寸 px |
| --- | --- | --- | --- | --- |
| 将「快捷互动录入 + 近期互动时间轴」合二为一的高频销售跟进主卡。 | [快捷录入与互动记录](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43975) | `composite-activity` | `COMPONENT` | 608 × 368 |
| 在一张复合卡中联动呈现「回款/毛利/待回款指标 + 成本构成条 + 4 期回款计划」。 | [经营指标与分期回款](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43976) | `composite-finance` | `COMPONENT` | 608 × 368 |
| 把「回款进度条 + 分期明细」与「订单内增购与维保机会」组合，打通履约与二次变现。 | [回款进度与增购清单](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-43977) | `composite-collection` | `COMPONENT` | 608 × 368 |

## 15　基础档案与关联图谱

| 选用场景 | 原稿 | 短名 | 类型 | 尺寸 px |
| --- | --- | --- | --- | --- |
| 在客户详情页完整呈现 24 项高密度基础档案（身份、分类、工商、银行、地址、规模、结算、归属）。 | [基础档案（三列 24 项）](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3751-15604) | `profile-archive` | `FRAME` | 608 × 480 |
| 以最清晰、易读的两层放射胶囊网络展示客户全量关联实体（6 个一级核心单据 + 16 个二级衍生单据）。 | [关联图谱 · 极简扁平知识图谱](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3751-15681) | `graph-flat` | `FRAME` | 608 × 480 |
| 按四大业务域（商机售前/订单履约/财务回款/客户协同）分区聚合并用 3D 堆叠柱体现各域体量与主链路聚焦。 | [关联图谱 · 2.5D 等轴测六边形拓扑](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3751-15792) | `graph-hex-iso` | `FRAME` | 608 × 480 |
| 以高质感白瓷阶梯底座 + 蓝釉发光管线串联核心客户与商机、报价、订单、收款、联系人等主干链路。 | [关联图谱 · 白瓷蓝釉 2.5D 立体沙盘](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3751-15956) | `graph-porcelain` | `FRAME` | 608 × 480 |
| 用三层同心半圆穹顶（核心主实体 / 业务单据 / 衍生明细）精密呈现 25 类实体的层级关系、高亮链路与四域占比。 | [关联图谱 · 精密半圆径向图谱](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3751-16080) | `graph-radial` | `FRAME` | 608 × 480 |
| 以 3D 光学液态玻璃晶核渲染底图叠加 4 张毛玻璃业务域卡与遥测底栏，呈现高管/旗舰级视觉冲击力。 | [关联图谱 · 3D 光学液态沙盘](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3751-16229) | `graph-liquid-3d` | `FRAME` | 608 × 480 |
