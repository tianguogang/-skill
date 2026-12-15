---
name: aiibii-publish-push
description: 将外部 AI 工具（Claude Code / Cursor / Codex / Gemini / ChatGPT 等）在本地生成的微信公众号 HTML 推文与本地图片一键上传并推送到 AI 稿派（aiibii-modules-wx-editor）草稿箱，推送后可直接在 Web 编辑器与微信小程序中预览、微调并同步到微信公众平台草稿箱。当用户说「推送到 AI 稿派」「同步到小程序」「导入公众号草稿」或完成本地推文生成准备入库时触发。
---

# AI 稿派外部推送

在虚拟环境安装公共连接器。此 Skill 只提取标题与摘要，登录、图片直传和稿件导入统一交给 Bridge。

```sh
python -m pip install git+https://gitee.com/ai_yunqi/aiibii-wx-bridge.git
aiibii-bridge login
aiibii-bridge whoami
```

在本 Skill 所在目录执行以下命令。先核对标题和图片清单，用户要求推稿时再执行第二条。

```sh
python scripts/push_to_aiibii.py --html /path/to/article.html --dry-run
python scripts/push_to_aiibii.py --html /path/to/article.html
```

- 支持 `--title`、`--summary`、`--source-app`、`--idempotency-key`。默认使用连接器配置的网关和当前登录身份。禁止把凭据传给模型、命令行或写进 Skill。
- 图片请放在文章目录或子目录，使用 PNG 或 JPEG。先获得使用授权，外链图片需自行替换为有权使用的本地图片。
- 只导入稿派草稿箱。同步微信草稿需单独授权，公开发表需用户在站内确认。
- 网络中断按相同请求及幂等键重试。若微信写入结果未知，应先核对任务，禁止自动重发。
