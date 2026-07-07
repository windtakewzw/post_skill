# 海报设计规范

定义地产宣传海报的通用设计标准。跨项目共享，各项目通过 `rules/{项目}/rules.md` 覆写品牌色、Logo、卖点等。

---

## 一、海报类型与用途

| 类型 | `--poster-type` | 用途 | 典型场景 |
|------|----------------|------|---------|
| 开盘海报 | `launch` | 项目开盘/示范区开放/认筹启动 | 朋友圈、公众号、围挡 |
| 热销海报 | `hot-sales` | 销售战绩播报（"劲销X亿"） | 朋友圈刷屏、销售私信 |
| 价值海报 | `value` | 区位/配套/产品力亮点 | 朋友圈、售楼处展板 |
| 节日海报 | `holiday` | 节日借势祝福+品牌露出 | 朋友圈、业主群 |
| 户型海报 | `floorplan` | 明星户型推荐 | 朋友圈、户型图配文 |
| 优惠海报 | `promotion` | 限时折扣/特价房/活动 | 朋友圈、社群转发 |
| 品牌海报 | `brand` | 开发商品牌/项目调性 | 朋友圈、公众号封面 |

---

## 二、尺寸预设

| 尺寸名 | 比例 | 像素 | Seedream size | 用途 |
|--------|------|------|--------------|------|
| `phone` | 9:16 | 1080×1920 | `2304x4096` | 朋友圈/微信群（主力） |
| `square` | 1:1 | 1080×1080 | `2304x2304` | 朋友圈九宫格/头像 |
| `print` | 3:4 | 1728×2304 | `2304x3072` | A4打印/售楼处展板 |
| `wide` | 16:9 | 1920×1080 | `4096x2304` | 公众号封面/电子屏 |
| `story` | 9:16 | 1080×1920 | `1080x1920` | 微信视频号封面（轻量） |

默认尺寸为 `phone`（9:16 竖屏），如需打印/展板场景使用 `print`。

---

## 三、排版层级

海报从上到下的视觉层级：

```
┌────────────────────┐
│   品牌标识区         │  Logo + 项目名（顶部或底部均可）
├────────────────────┤
│                     │
│   主标题             │  最大字号，3-8字，视觉焦点
│   （如"耀世开盘"）    │
│                     │
├────────────────────┤
│   副标题/日期        │  补充信息，字号次之
│   （如"12月28日 盛大开放"）│
├────────────────────┤
│   卖点区             │  2-3个核心卖点，icon+文字
│   📍 地铁口500m     │
│   🏠 海景现房       │
│   💰 总价198万起    │
├────────────────────┤
│   CTA区             │  联系方式/二维码/项目地址
│   VIP LINE: xxx     │
└────────────────────┘
```

Seedream 生成时，提示词需明确描述这些层级和文字位置，因为它是从像素层面生成整个画面，不会"排版"——排版是 prompt 描述出来的。

---

## 四、按人设的视觉风格

复用小红书图片生成规则的视觉风格体系：

| 人设类型 | 色调 | 光线 | 氛围 | 适用项目 |
|---------|------|------|------|---------|
| `investment-advisor` | 冷色调：藏蓝、银色、白、蓝灰 | 明亮、干净、专业 | 自信、权威 | 改善/高端盘 |
| `lifestyle-advisor` | 暖色调：米色、木色、金色、鼠尾草绿 | 柔光、金色时刻 | 温暖、宜人、宁静 | 海景/度假盘 |
| `family-advisor` | 中性调：暖灰、浅蓝、柔和绿 | 漫射自然光 | 温馨、安全、实用 | 刚需/学区盘 |

---

## 五、色彩与字体

### 色彩原则

- 主色以项目品牌色为准（从 `rules/{项目}/rules.md` 读取），默认：`#1a3a5c`（深蓝）
- 辅助色用于卖点区点缀，默认：`#c9a96e`（金色）
- 背景避免纯白——微妙的纹理或渐变更显高级
- 文字与背景对比度 ≥ 4.5:1（无障碍标准）

### 字体风格（Prompt 描述用）

Seedream 不指定具体字体文件，而是通过 prompt 描述字体风格：

- **主标题**：bold modern Chinese typography, large display font, elegant
- **副标题**：clean sans-serif, medium weight, refined
- **卖点文字**：readable modern type, light
- **品牌名**：premium serif or custom lettering

---

## 六、提示词构建原则

Seedream 对英文 prompt 响应更好，但海报文字内容必须以中文形式体现在 prompt 中（Seedream 4.0+ 支持中文文字生成）。提示词结构：

```
[1. 海报类型定义] A professional real estate {poster_type} poster.
[2. 主视觉] The poster features {visual_scene}, with {decorative_elements}.
[3. 排版] Large Chinese title "{title}" in {position}, {typography_style}.
   Subtitle "{subtitle}" below the title.
[4. 卖点区] Key highlights listed with icons: {selling_points}.
[5. 品牌] Logo and brand name "{brand_name}" at {logo_position}.
[6. 色调] Color palette: {primary}, {secondary}. {lighting} lighting.
[7. 质感] Premium paper texture / matte finish / gold foil accents.
[8. 尺寸] {size_description} format, clean modern layout.
[9. 约束] Professional real estate marketing, no QR code, no watermarks,
   no phone numbers in the main image area.
```

### 按海报类型的场景调优

| 海报类型 | 场景关键词 | 情感基调 |
|---------|-----------|---------|
| `launch` | grand opening, red carpet, golden accents, celebration | 隆重、期待 |
| `hot-sales` | bold numbers, red highlights, urgency, celebration | 热烈、紧迫 |
| `value` | clean infographic, elegant icons, spacious layout | 专业、可信 |
| `holiday` | seasonal elements, warm festive atmosphere | 温馨、喜庆 |
| `floorplan` | architectural blueprint elegance, clean lines | 精致、专业 |
| `promotion` | bold price display, limited-time feel, attention-grabbing | 紧迫、超值 |
| `brand` | minimal, premium, lifestyle imagery, magazine quality | 高端、调性 |

---

## 七、合规标注

所有 AI（Seedream）生成的海报必须标注：

| 场景 | 标注文字 | 位置 |
|------|---------|------|
| 纯 text2img 生成 | "概念示意图，以实际为准" | 底部小字 |
| 基于效果图的 img2img | "效果图仅供参考" | 底部小字 |
| 基于实景照片的 img2img | 无需标注 | — |
| 包含价格信息 | "有效期至{日期}，具体以现场公示为准" | 价格附近 |

标注文字需以合理字号渲染在画面中（太小 seedream 可能忽略），但不要破坏整体设计感。

---

## 八、负面提示词（全局）

所有 prompt 统一追加以下负面约束：

```
text overlay covering faces, distorted human faces, extra fingers,
blurry, low quality, cartoon, illustration style, 3D render look,
cluttered composition, messy typography, overlapping text,
watermarks, QR codes, phone numbers, website URLs,
oversaturated colors, harsh shadows, dark and moody lighting
```

---

## 九、项目配置覆写

各项目在 `rules/{项目}/rules.md` 中覆写以下字段：

```yaml
poster:
  brand_name: "项目名"          # 必填
  developer: "开发商名"          # 可选
  logo_description: "logo特征描述" # 给 Seedream 的文字描述，非文件路径
  primary_color: "#1a3a5c"      # 主色
  secondary_color: "#c9a96e"    # 辅助色
  persona_type: "lifestyle-advisor"  # 人设类型 → 视觉风格
  selling_points:               # 核心卖点（2-4条）
    - "海景现房"
    - "地铁口500米"
  tagline: "品质生活，从此开始"   # 品牌slogan
  contact:                      # 联系方式
    hotline: "0898-xxxxxxx"
    address: "海口市xxx路"
```

`logo_description` 为文字描述（非文件路径），Seedream 根据描述在画面中生成一个风格匹配的 logo 占位符。如需真实 logo，生成后人工替换。
