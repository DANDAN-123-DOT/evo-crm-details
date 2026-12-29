# 在 Figma 复用 EVO CRM 详情页组件

[源画板](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=3330-42007) 位于 `EVO Crm` 文件（`fileKey: RMNHODwNkzRvyObMX3RyR4`），页面 `草稿勿看`（`pageId: 8:2`），根 Frame 为 `组件汇总整理`（`3330:42007`，`1920 × 7156 px`），快照日期 `2026-12-29`。

## 1. 先区分原稿的 3 种节点结构

| 分组 | 节点类型 | 卡片表面所在层级 | 同文件推荐复用方式 |
| --- | --- | --- | --- |
| 第 01–04、06–14 组（53 张） | `COMPONENT` | 外层 `COMPONENT` 透明纵向 Auto Layout，内部唯一子 `FRAME` 承载白底与 18 px 圆角（62 px 摘要条为 16 px） | 优先 `create_instance` 创建组件实例，再覆盖文字/颜色/显隐；如需大幅增删结构再 `detach_instance` 或改副本 |
| 第 05 组数据表格（3 张） | `COMPONENT` | 外层 `COMPONENT` 本身直接承载白底与 18 px 圆角，直接包含标题、表头、行与合计 | 同上，优先 `create_instance`；注意调整表格行数时先确认组件是否启用了纵向 Auto Layout |
| 第 15 组基础档案与关联图谱（6 张） | `FRAME` | 直接为 `608 × 480` 可编辑 `FRAME`（白底 + 18 px 圆角） | 使用 `clone_node` 复制后 `reparent_nodes` 移入目标画板，**严禁直接修改源画板上的原卡** |

## 2. 离线查原卡与图层

1. 用 `python3 scripts/evo.py show <短名>` 查看原节点 ID、类型（`COMPONENT` 或 `FRAME`）、尺寸、结构分区 `parts` 与预览图路径 `previewPath`。
2. 用 `python3 scripts/evo.py layers <短名> --depth 1` 检查顶层结构，或用 `--texts` 列出全部可替换文案；指定子图层可用 `--node <id>`。
3. 无 Figma 在线权限时，可直接依据 `assets/previews/<slug>.png`、`assets/layers/<slug>.json`、`references/tokens.json` 与 `assets/evo-detail.css` 完成选型、评审或前端实现。

## 3. 同文件落稿流程

### 路径 A：Figwright 本地 MCP（推荐）

1. 先调用 `list_files` 确认 `EVO Crm` 已连接；多文件打开时先用 `use_file` 绑定目标会话，再核对目标画板 ID。
2. **复用第 01–14 组（`COMPONENT`）**：
   - 使用 `create_instance` 传入 `componentId`（如 `3330:43931`）和目标 `parentId`，再按需设置 `x/y` 或 Auto Layout 布局属性。
   - 若要深度改结构（如增删行项、替换复杂内容），可对已落入目标画板的实例执行 `detach_instance` 后再编辑，源库组件保持不动。
3. **复用第 15 组（`FRAME`）**：
   - 使用 `batch` 组合 `clone_node`（复制源 Frame）与 `reparent_nodes`（`nodeIds: ["$0"]`, `newParentId: 目标画板 ID`），再用 `set_position` 放置到目标列。
4. **新建辅助容器注意事项**：
   - 所有纯布局分组的透明 Auto Layout Frame 必须显式传入 `fills: []`（否则 Figma 默认填充白底）。
   - 禁止在 `TEXT` 节点中用 `✓`、`×`、`↗`、`▸`、`•` 等 Unicode 字符假扮图标，务必克隆原稿内的矢量图标或绘制 `VECTOR`。

### 路径 B：官方 Figma MCP / Plugin API

- 按对应 Figma MCP 指南载入前置规范；对 `COMPONENT` 用 `component.createInstance()`，对 `FRAME` 用 `node.clone()` 并立即 `targetParent.appendChild(copy)`。编辑文字前先 `await figma.loadFontAsync(textNode.fontName)`。

## 4. 改宽度与等比缩放规则

- **常规业务卡（第 01–14 组 + `profile-archive`）**：改宽时先调整卡片外宽与内部面板宽（`W - 44`），再重算列宽与长文本 `FILL` 约束；不要整卡粗暴缩放导致字号变形。
- **2.5D 等轴测与半圆图谱（`graph-hex-iso`、`graph-porcelain`、`graph-radial`）**：
  - 几何图形（`VECTOR`、`ELLIPSE`）必须围绕中心严格**等比缩放**（保持 30° 等轴测角或正圆半弧），禁止非等比拉伸。
  - 标签胶囊与文字节点保持原字号和原尺寸，只按缩放变换重算中心坐标。
- **3D 光学液态沙盘（`graph-liquid-3d`）**：
  - 底图 `3D 光学液态玻璃主视觉` 原始分辨率为 `1152 × 864`（严格 4:3，`scaleMode: FILL`）。在 `576 × 408` 舞台下上下各裁切 `12 px`。若修改舞台尺寸，必须根据新的 `cropY = (W × 3/4 - H) / 2` 重新校准 5 处光学锚点圆核与引线位置。

## 5. 跨文件重建

原节点 ID 与本地变量 ID 仅在 `EVO Crm` 文件内有效。跨文件使用时：
1. 先查询目标文件已有的 `semi_global` / 语义变量或组件库。
2. 依据 `assets/layers/<slug>.json` 的分区结构、文字样式、配色与圆角重建可编辑 Auto Layout 卡片；矢量图形用原路径重建，标题、数字、状态胶囊保持真实文本可编辑。

## 6. 落稿后必检项

- 导出目标画板与关键单卡截图检查：宽度是否齐平（默认 `608 px`）、槽宽是否 `8 px`、同行高度是否协调。
- 检查文字无截断/意外折行、数字小计与合计一致、12 种状态语义无混淆、无权限卡不泄露真实金额。
- 确认源画板 `3330:42007` 未被意外修改或移动。
