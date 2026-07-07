# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概述

为 **Pi AI agent** 开发的地产宣传海报生成技能。通过火山引擎 Seedream 模型实现文生图（text2img）和图生图（img2img），为房地产项目自动生成宣传海报、传单、朋友圈物料等营销视觉资产。

目标运行环境是 Pi（而非 Claude Code），因此技能设计需考虑 Pi 的工具生态差异（无内置 Task/TodoWrite、无可选 subagent 工具）。技能通过 SKILL.md 定义触发条件和流程，核心生成逻辑由 Python 脚本调用 Seedream API 完成。

## Seedream API 参考（火山引擎 Ark）

> 官方文档：https://www.volcengine.com/docs/82379/1541523?lang=zh
> 教程页面：https://www.volcengine.com/docs/82379/1824121?lang=zh

### 端点与认证

```
POST https://ark.cn-beijing.volces.com/api/v3/images/generations
Authorization: Bearer {SEEDREAM_API_KEY}
Content-Type: application/json
```

### 可用模型

| 模型 | Model ID | 分辨率 | 特性 |
|------|----------|--------|------|
| **Seedream 5.0 lite** | `doubao-seedream-5-0-260128` | 2K / 3K | 联网搜索、组图、流式、png输出、提示词优化 |
| Seedream 4.5 | `doubao-seedream-4-5-251128` | 2K / 4K | 组图、流式、提示词优化 |
| Seedream 4.0 | `doubao-seedream-4-0-250828` | 1K / 2K / 4K | guidance_scale、组图、流式、提示词优化 |

本项目默认使用 **Seedream 5.0 lite**（`doubao-seedream-5-0-260128`）。

### 请求参数

#### 必填

| 参数 | 类型 | 说明 |
|------|------|------|
| `model` | string | 模型 ID，如 `doubao-seedream-5-0-260128` |
| `prompt` | string | 文本提示词，支持中英文，建议 ≤300 汉字或 ≤600 英文单词 |

#### 可选（核心）

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `size` | string | `2048x2048` | 预设 `1K`/`2K`/`3K`/`4K` 或精确像素 `WxH`。5.0 总像素范围 [3686400, 16777216]，宽高比 [1/16, 16] |
| `image` | string/array | — | 参考图（图生图），支持 URL 或 Base64（`data:image/<fmt>;base64,...`），最多 14 张 |
| `response_format` | string | `url` | 返回格式：`url`（链接 24h 有效）或 `b64_json`（Base64） |
| `watermark` | boolean | `true` | 是否添加"AI生成"水印（右下角）。**生成正式海报须设为 `false`** |
| `output_format` | string | `jpeg` | 输出格式：`png` 或 `jpeg`。png 仅 5.0 lite 支持 |
| `stream` | boolean | `false` | 是否流式输出（4.0/4.5/5.0 lite 支持） |
| `seed` | integer | — | 随机种子，`-1` 为随机 |
| `guidance_scale` | float | — | 文本引导强度 [1, 10]，仅 4.0 支持（5.0 不支持） |
| `optimize_prompt_options` | object | — | 提示词优化：`{"mode": "standard"}` 或 `"fast"`（4.0/4.5/5.0 lite 支持） |
| `sequential_image_generation` | string | `disabled` | 组图控制：`auto`（自动判断）或 `disabled`（单图）。输出图 ≤15 张 |
| `sequential_image_generation_options` | object | — | 组图配置：`{"max_images": 5}`，范围 [1, 15] |
| `tools` | array | — | 工具调用：`[{"type": "web_search"}]` 开启联网搜索（仅 5.0 lite） |

#### 尺寸预设参考

| 预设 | 1:1 | 4:3 | 16:9 | 9:16（竖屏海报） |
|------|-----|-----|------|-----------------|
| 1K | 1024×1024 | 1152×864 | 1280×720 | 720×1280 |
| 2K | 2048×2048 | 2304×1728 | 2560×1440 | 1440×2560 |
| 3K | 3072×3072 | 3456×2592 | 3840×2160 | 2160×3840 |
| 4K | 4096×4096 | 4608×3456 | 5120×2880 | 2880×5120 |

本项目海报的推荐尺寸：`1440x2560`（2K 9:16 竖屏）或 `2160x3840`（3K 9:16 竖屏，高质量打印）。

### 响应格式

```json
{
  "model": "doubao-seedream-5-0-260128",
  "created": 1757321139,
  "data": [
    {
      "url": "https://...",       // response_format=url 时
      "b64_json": "...",          // response_format=b64_json 时
      "size": "1440x2560"         // 实际输出尺寸（宽x高）
    }
  ],
  "usage": {
    "generated_images": 1,
    "output_tokens": 15904,       // sum(长x宽)/256 取整
    "total_tokens": 15904
  }
}
```

- `url` 有效期为 24 小时，需及时下载
- API 返回的 `size` 可能与请求的 `size` 略有不同（模型会调整为最接近支持的分辨率）
- 错误响应格式：`{"code": <错误码>, "message": "<错误描述>"}`

### 两种生成模式

- **text2img（文生图）**：纯文本提示词生成，不传 `image` 参数。适用于封面、CTA、数据卡片等设计型图片。标注"概念示意图，以实际为准"。
- **img2img（图生图）**：传入 `image` 参数（Base64 编码的参考图），基于参考图生成。适用于有实景照片/效果图素材时。效果图标注"效果图仅供参考"，实景照片无需标注。

### 注意事项

- `watermark` 默认为 `true`，会在右下角添加"AI生成"文字。**生产海报时必须显式设置 `watermark: false`**，否则海报上会出现多余标注。
- Seedream 5.0 不支持 `guidance_scale` 参数（仅 4.0 支持），传了会被忽略。
- 旧版 API 的 `init_image`、`strength`、`scale`、`ddim_steps`、`negative_prompt` 等参数在 5.0 中已废弃或改名，参见下表：

| 旧参数 (imager.py) | 新版替代 |
|-------------------|---------|
| `init_image` | `image`（数组，支持多张） |
| `strength` | 无直接替代（5.0 自动处理） |
| `scale` | `guidance_scale`（仅 4.0） |
| `ddim_steps` | 已移除（模型内部处理） |
| `negative_prompt` | 已移除（模型内部处理） |

### 参考实现

- `~/.claude/plugins/xhs/scripts/imager.py` — 旧版 API 参数风格（init_image/strength/scale/ddim_steps），提示词构建仍可参考
- `D:\post_skill\scripts\poster.py` — 新版 API 参数风格（image/watermark/output_format），海报场景专用

## 与 xhs 插件的关系

```
~/.claude/plugins/xhs/          ← 小红书内容运营系统
  ├── skills/generate/          ← 文案生成（也会生成配图）
  ├── skills/publish/           ← 浏览器自动化发布
  ├── rules/copywriting-rules.md ← 文案规范（去AI味/合规）
  ├── rules/image-rules.md      ← 配图策略（Seedream 提示词规范）
  ├── rules/hashtag-rules.md    ← 标签策略
  └── scripts/imager.py         ← Seedream 调用脚本（本项目参考实现）

D:\post_skill/                  ← 本项目：海报技能
  ├── SKILL.md                  ← 技能入口（Pi agent 加载）
  ├── scripts/                  ← 海报生成脚本（调用 Seedream）
  ├── templates/                ← 海报模板定义
  └── rules/                    ← 海报设计规范
```

职责划分：
- **xhs 插件**：内容运营闭环 — 文案撰写 → 配图生成 → 发布到小红书 → 评论监控与回复
- **本项目**：独立海报生成 — 不依赖小红书发布流程，产出适用于打印、朋友圈、售楼处展示等场景的宣传海报

## 路径约定

- **共享资源**：`~/.claude/plugins/xhs/` — venv、Seedream 参考实现、通用合规规则
- **项目资源**（CWD）：`rules/{项目}/`、`materials/{项目}/`、`output/{项目}/` — 项目专属

## Pi Agent 适配要点

本技能运行在 Pi 上，需注意 Pi 与 Claude Code 的工具差异：
- Pi 无内置 Task/TodoWrite 工具 — 任务追踪使用 Markdown checklist 或 TODO.md
- Pi 无内置 subagent 工具（可选安装 `pi-subagents` 包）— 默认顺序执行
- 技能流程设计应自包含，不依赖 Claude Code 特有功能（如 Workflow、CronCreate）
- 生成结果输出到 `output/{项目}/` 目录，由 Pi agent 直接读取和使用

## 规则文件约定

```
rules/
├── poster-rules.md     # 海报设计规范（排版/配色/字体/输出尺寸）
└── {项目}/
    └── rules.md         # 项目专属规则（品牌色/Logo/项目卖点/禁忌）
```

## 素材库约定

```
materials/{项目}/
├── media/photos/       # 实景照片（优先用于 img2img）
├── media/renders/      # 效果图（次选，需标注）
├── media/logos/        # 项目/开发商 Logo
└── docs/               # 项目文档（卖点/户型/配套说明，Markdown 格式）
```

## 合规红线（房地产广告）

生成任何海报必须遵守：
- 广告法禁用词：禁止出现"最好""第一""唯一""顶级""国家级""包赚""稳涨"
- 不承诺学区/学位（注明"以教育局当年公布为准"）
- 不承诺回报率/升值幅度
- AI 生成图必须标注"概念示意图，以实际为准"
- 效果图必须标注"效果图仅供参考"
- 价格信息须标注有效期
- 禁止虚假折扣/价格信息
