---
name: post
description: Use when generating or batch-producing real estate promotional posters (地产宣传海报) via Seedream text2img/img2img, or when maintaining poster design rules including layout, typography, color schemes, and compliance standards
---

# 地产海报生成

读取项目规则和海报模板，通过火山引擎 Seedream API 为房地产项目生成宣传海报。

## 触发方式

用户通过自然语言调用，无需记忆命令。典型触发语：

- "生成 {项目名} 的 {节日/类型} 海报" — 如 **"生成海府大院的端午节海报"**
- "帮我做一张 {项目名} 的开盘海报"
- "给 {项目名} 做一套宣传海报"
- "做一张 {项目名} 的热销海报，标题写 xxx"
- "给 {项目名} 做张节日海报，中秋节"

Agent 自动从用户输入中提取：项目名、海报类型、节日名称、自定义标题等参数。

## 路径约定

- **技能资源**：`D:\post_skill\`（本目录）— poster.py、prompt 模板、设计规范
- **xhs 插件**：`~/.claude/plugins/xhs/` — venv
- **项目资源**（CWD）：`rules/{项目}/`、`materials/{项目}/`、`output/{项目}/` — 项目专属

## 规则文件

```
D:\post_skill\rules\
└── poster-rules.md          # 海报设计规范（尺寸/排版/配色/合规）

D:\post_skill\templates\
└── poster-prompts.md        # 7种海报类型的提示词模板

{项目目录}/rules/{项目}/
└── rules.md                  # 项目规则（含 poster: 配置段）
```

生成海报前必须 Read 对应的 `rules/{项目}/rules.md`（获取品牌色/Logo描述/卖点）和 `D:\post_skill\rules\poster-rules.md`（获取设计规范）。如需提示词参考，Read `D:\post_skill\templates\poster-prompts.md`。

## 项目配置

`rules/{项目}/rules.md` 中需包含 `poster:` 配置段：

```yaml
poster:
  brand_name: "海府大院"
  developer: "海南xxx置业"
  logo_description: "简约新中式风格logo，由传统建筑轮廓线条和文字组成"
  primary_color: "#1a3a5c"
  secondary_color: "#c9a96e"
  persona_type: "lifestyle-advisor"
  selling_points:
    - "海景现房"
    - "地铁口500米"
    - "总价198万起"
  tagline: "品质生活，从此开始"
  contact:
    hotline: "0898-xxxxxxx"
    address: "海口市xxx路xxx号"
```

## 生成流程

### 自然语言输入 → 参数解析

当用户说"**生成海府大院的端午节海报**"时，Agent 按以下步骤处理：

**第 1 步：解析用户输入**

从自然语言中提取：
- 项目名：`海府大院` → 查找 `rules/海府大院/rules.md`
- 关键词 `端午节` → 同时命中"节日"类别 → 海报类型 = `holiday`，节日 = `dragon-boat`

常见节日关键词映射：
| 用户说 | 海报类型 | --holiday |
|--------|---------|-----------|
| 春节/过年/新春 | `holiday` | `spring-festival` |
| 中秋/月饼/团圆 | `holiday` | `mid-autumn` |
| 国庆/十一/黄金周 | `holiday` | `national-day` |
| 元旦/新年/跨年 | `holiday` | `new-year` |
| **端午**/粽子/龙舟 | `holiday` | **`dragon-boat`** |
| 七夕/情人节 | `holiday` | `qixi` |

其他海报类型的关键词映射：
| 用户说 | 海报类型 |
|--------|---------|
| 开盘/开放/认筹/启幕 | `launch` |
| 热销/劲销/销冠/售罄/战报 | `hot-sales` |
| 价值/卖点/配套/区位/地段 | `value` |
| 户型/三房/四房/别墅 | `floorplan` |
| 优惠/折扣/特价/促销/限时 | `promotion` |
| 品牌/形象/调性 | `brand` |

**第 2 步：Read 项目规则**

Read `rules/{项目}/rules.md` → 提取 `poster:` 段获取品牌参数。

如果项目规则文件不存在，询问用户提供：
- 品牌名（必填）
- 主色/辅助色（可用默认值）
- 核心卖点（2-4条）

**第 3 步：推导标题**

如果用户未显式指定标题，Agent 根据海报类型自动推导：

| 海报类型 | 默认标题推导 |
|---------|------------|
| `holiday` + 端午 | "端午安康 {brand_name}" 或 "粽享美好生活" |
| `holiday` + 中秋 | "中秋快乐 {brand_name}" |
| `holiday` + 春节 | "恭贺新禧 {brand_name}" |
| `launch` | "{brand_name} 耀世开盘" |
| `hot-sales` | 询问用户具体数据（"劲销X亿？首开去化率？"） |
| `value` | 从 selling_points 提炼 |
| `brand` | 从 tagline 取或用 "{brand_name}" |
| `promotion` | 询问具体优惠（折扣/特价房源） |

**第 4 步：构建并执行命令**

```bash
source ~/.claude/plugins/xhs/venv/Scripts/activate && \
  python D:\post_skill\scripts\poster.py \
    --poster-type holiday \
    --title "端午安康" \
    --subtitle "海府大院 敬呈" \
    --brand-name "海府大院" \
    --developer "海南xxx置业" \
    --style lifestyle-advisor \
    --primary-color "#1a3a5c" \
    --secondary-color "#c9a96e" \
    --selling-points "海景现房,地铁口500米,总价198万起" \
    --tagline "品质生活，从此开始" \
    --holiday dragon-boat \
    --size phone \
    --output-dir output/海府大院/20260707_holiday_dragonboat/
```

**第 5 步：报告结果**

```markdown
✅ 已生成端午节海报：
- 输出目录：output/海府大院/20260707_holiday_dragonboat/
- 海报类型：节日海报（端午）
- 生成模式：text2img
- 合规标注：概念示意图，以实际为准
- 尺寸：1080×1920（朋友圈竖屏）
```

### 批量生成

用户说"帮我给 {项目} 做一套海报"时：

1. Read 项目规则 → 了解项目调性和卖点
2. 确认需要的海报类型组合（通常 3-5 种）：
   - 常规套餐：`launch` + `value` + `brand`
   - 促销套餐：`hot-sales` + `promotion` + `value`
   - 节日套餐：`holiday` + `brand`
3. 逐张生成（同单张流程），存到不同子目录

## 海报类型速查

| 类型 | CLI 参数 | 典型标题 | 适用场景 |
|------|---------|---------|---------|
| 开盘 | `launch` | 耀世开盘 | 开盘/开放/认筹 |
| 热销 | `hot-sales` | 劲销8亿 | 销售战绩播报 |
| 价值 | `value` | 为什么懂行的人都在看这里 | 区位/配套/产品力 |
| 节日 | `holiday` | 中秋快乐 | 节日借势祝福 |
| 户型 | `floorplan` | 建面约120㎡ 三房两厅 | 明星户型推荐 |
| 优惠 | `promotion` | 限时特惠 总价198万起 | 折扣/特价房 |
| 品牌 | `brand` | 少数人的海 | 品牌调性/形象 |

## 合规检查清单

每张海报生成后确认：

- [ ] 是否标注了合规文字？（text2img → "概念示意图，以实际为准"；效果图 img2img → "效果图仅供参考"）
- [ ] 是否包含广告法禁用词？（最好/第一/唯一/顶级/国家级/包赚/稳涨）
- [ ] 是否承诺了学区/回报率？（禁止）
- [ ] 价格信息是否标注了有效期？
- [ ] prompt 中是否指定了 "no QR codes, no phone numbers"？

## 尺寸速查

| 场景 | `--size` | 像素 |
|------|---------|------|
| 朋友圈/微信群 | `phone` | 1080×1920 |
| 朋友圈九宫格 | `square` | 1080×1080 |
| 打印/展板 | `print` | 1728×2304 |
| 公众号封面 | `wide` | 1920×1080 |
| 轻量快速 | `story` | 1080×1920 |

## 规则维护

修改海报设计规则时：

- **调整视觉风格**：Edit `.claude/skills/post/rules/poster-rules.md` 中的人设视觉风格表
- **修改提示词模板**：Edit `.claude/skills/post/templates/poster-prompts.md` 中对应类型的模板
- **新增海报类型**：在 `poster-prompts.md` 添加新模板 + 在 `poster.py` 的 `PROMPT_BUILDERS` 注册
- **调整尺寸预设**：Edit `poster.py` 的 `SIZE_PRESETS` 字典
- **项目品牌配置**：Edit `rules/{项目}/rules.md` 的 `poster:` 段
