# aiibii-wx-skills

微信公众号编辑器（aiibii）专用 Skill 仓库，从后端模块 `aiibii-modules-wx-editor` 解耦，按领域拆分管理。

## 目录结构

- `shared/common-rules.md`：所有领域共用的微信 HTML 兼容红线、内联样式约束、SVG/素材规范、通用组件结构与 JSON 输出协议。
- `skills/<skill-id>/SKILL.md`：各细分领域独立 Skill 定义：
  - `wx-education`：教育类
  - `wx-festival`：节日节气类
  - `wx-tech`：科技类
  - `wx-gov`：党政公益类
  - `wx-lifestyle`：生活文旅类
  - `wx-health`：健康养生类
  - `wx-business`：商业营销类
- `registry.json`：Skill 清单索引，记录 `id`、`name`、`description`、`path`、`shared` 依赖及适用场景标签。
