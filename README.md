# aiibii-wx-skills

微信公众号编辑器（aiibii）专用 Skill 仓库，从后端模块 `aiibii-modules-wx-editor` 解耦，按领域与粒度拆分管理。

## 目录结构

- `shared/common-rules.md`：所有领域共用的微信 HTML 兼容红线、内联样式约束、SVG/素材规范、通用组件结构与 JSON 输出协议。
- `shared/anti-ai-craft-guide.md`：**去 AI 化精排工艺与新样式制作指南**，明确严禁生成 AI 画风/套壳换色模板与廉价几何假插画/假二维码，记录人工精排拆解与杂志级版面经营方法。
- `skills/<skill-id>/SKILL.md`：各细分领域独立 Skill 定义与人工精排参考（`references/`）：
  - `wx-education`：教育类（8 套精排）
  - `wx-lifestyle`：生活文旅类（8 套精排）
  - `wx-festival`：节日节气类（3 套精排）
  - `wx-gov`：党政公益类（3 套精排）
  - `wx-business`：商业营销类（2 套精排）
  - `wx-tech`：科技类（2 套精排）
  - `wx-health`：健康养生类（1 套精排）
  - `wx-components-guide-mark`：通用引导与标记单组件库（11 个单组件）
- `registry.json`：Skill 清单索引，记录 `id`、`name`、`styleScope`、`description`、`path`、`shared` 依赖及适用场景标签。
