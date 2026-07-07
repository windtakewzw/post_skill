# 海报提示词模板

各海报类型的 Seedream text2img 提示词模板。变量用 `{var}` 表示，由 `poster.py` 读取项目配置后填充。

Seedream 对英文 prompt 响应更好，但中文文字内容需要在 prompt 中以引号标注（Seedream 4.0+ 支持中文渲染）。

---

## 通用提示词框架

```
Professional real estate poster design in 9:16 vertical format.
{purpose_sentence}
The poster features {visual_scene}.
Large bold Chinese title "{title}" positioned prominently at {title_position},
in elegant modern display typography with {title_style}.
Subtitle "{subtitle}" in smaller refined sans-serif below the title.
{key_highlights_section}
{brand_section}
Color palette: {primary_color} and {secondary_color}, {lighting} lighting.
{mood_texture}
{specific_elements}
Negative: no QR codes, no phone numbers, no watermarks,
no human faces, no distorted text, clean professional layout.
```

---

## 一、开盘海报 (launch)

**用途**：项目开盘/示范区开放/认筹启动

**模板**：

```
A grand opening real estate poster for a new property launch.
The poster features a dramatic architectural exterior view with golden light rays
and elegant decorative elements suggesting celebration and prestige.
Large bold Chinese title "{title}" positioned in the upper center,
in luxurious gold display typography, like "耀世开盘" or "盛大启幕".
Subtitle "{subtitle}" showing date and event name below the title.
Key highlights: {selling_points_formatted} displayed as elegant icons with short labels.
Brand logo area at the bottom with "{brand_name}" and developer name "{developer}".
Color palette: {primary_color} with rich gold accents, dramatic warm lighting.
Premium atmosphere with subtle red and gold ceremonial elements.
Mood: grand, prestigious, momentous. Fine paper texture with gold foil effect.
```

**`{title}` 建议值**：耀世开盘 / 盛大启幕 / 不负期待 如约而至 / 12月28日 盛大开盘

**场景关键词**：grand opening, red carpet, gold accents, ceremonial, celebration

---

## 二、热销海报 (hot-sales)

**用途**：销售战绩播报（"首开劲销X亿""X月销冠"）

**模板**：

```
A real estate hot-sales announcement poster celebrating sales achievement.
Bold numerical display "{title}" as the main visual focus, in oversized impactful
typography with red and gold highlights, like "劲销8亿" or "单月破百套".
The number should be the most prominent element on the poster.
Subtitle "{subtitle}" adding context below.
Decorative elements: subtle celebration particles, geometric accent lines,
a sense of urgency and excitement.
Key highlights: {selling_points_formatted} as supporting badges or labels.
Brand: "{brand_name}" logo at bottom.
Color palette: {primary_color}, red accents, gold highlights, bright clean lighting.
Mood: energetic, exciting, urgent, celebratory. Bold and modern.
```

**`{title}` 建议值**：劲销8亿 / 首开告捷 / 单月劲销50套 / 热销全城

**场景关键词**：bold numbers, red celebration banners, urgency, FOMO, hot-selling

---

## 三、价值海报 (value)

**用途**：区位/配套/产品力单点价值展示

**模板**：

```
A clean and elegant real estate value-proposition poster.
The poster uses an infographic-inspired layout to present key selling points
of a premium property in a sophisticated way.
Main visual: {visual_scene} — a refined photograph-like image showing
{scene_description} with beautiful natural lighting.
Large elegant Chinese title "{title}" at the top, clean modern typography.
Three to four key value points displayed with minimalist icons:
{selling_points_formatted}
Brand: "{brand_name}" at the bottom, understated and premium.
Color palette: {primary_color} and {secondary_color}, bright clean lighting with soft shadows.
Mood: professional, trustworthy, premium but not flashy.
Subtle geometric lines frame the content. Magazine editorial quality.
```

**`{title}` 建议值**：为什么懂行的人都在看这里 / 地段论从未过时 / 好户型长什么样

**场景关键词**：clean infographic, elegant icons, spacious negative space, editorial

**`{visual_scene}` 按项目类型**：
- 海景盘：`coastal sunset view from a high-rise balcony`
- 地铁盘：`modern transit hub with sleek architecture at golden hour`
- 学区盘：`tree-lined avenue with families walking, warm morning light`
- 改善盘：`luxurious living room with floor-to-ceiling windows and city skyline`

---

## 四、节日海报 (holiday)

**用途**：节日借势祝福 + 品牌露出（中秋、国庆、元旦、春节等）

**模板**：

```
A warm festive holiday greeting poster for real estate brand.
The poster blends {holiday} elements with subtle property branding —
{holiday_visual_elements} naturally integrated into an elegant composition.
Greeting text "{title}" as the main headline, in warm festive typography.
Subtitle "{subtitle}" with holiday wishes and brand name.
Not overly commercial — the holiday mood comes first, branding is subtle.
Color palette: {holiday_colors}, warm and inviting lighting.
Soft bokeh or seasonal atmospheric effects.
Brand: "{brand_name}" logo discreetly placed, with slogan "{tagline}".
Mood: warm, sincere, festive but tasteful. Not a hard-sell advertisement.
```

**节日色彩参考**：

| 节日 | `{holiday_colors}` | `{holiday_visual_elements}` |
|------|-------------------|---------------------------|
| 春节 | red, gold, warm cream | lanterns, plum blossoms, paper-cut patterns |
| 中秋 | deep blue, gold, warm amber | full moon, osmanthus, lanterns, reunion imagery |
| 国庆 | red, gold, white | national flags, fireworks, celebratory ribbons |
| 元旦 | champagne gold, silver, white | fireworks, countdown elements, sparkles |
| 端午 | emerald green, gold, cream | bamboo leaves, rice dumplings, dragon boat motifs |
| 七夕 | rose pink, soft gold, cream | magpie bridge, starry sky, subtle romantic elements |

---

## 五、户型海报 (floorplan)

**用途**：明星户型推荐

**模板**：

```
An architectural-inspired real estate poster showcasing a premium apartment floorplan.
The composition balances clean architectural line drawing aesthetics with lifestyle imagery.
Main visual split into two zones: one side showing {lifestyle_scene} photography-style,
the other side hinting at clean architectural floorplan elegance.
Large refined Chinese title "{title}" in sophisticated typography.
Layout details displayed as elegant labels: {selling_points_formatted}
each with a clean geometric icon.
Color palette: {primary_color} with warm neutral tones, architectural blue-gray accents.
Bright diffused natural light, clean lines, uncluttered composition.
Brand: "{brand_name}" at the bottom.
Mood: sophisticated, architectural, aspirational. Like a design magazine spread.
```

**`{title}` 建议值**：建面约120㎡ 三房两厅 / 这个户型,看过的都说好 / CEO的云端私邸

**场景关键词**：architectural blueprint, floorplan elegance, clean lines, lifestyle aspiration

---

## 六、优惠海报 (promotion)

**用途**：限时折扣/特价房/促销活动

**模板**：

```
An attention-grabbing real estate promotion poster announcing a limited-time offer.
Bold price-focused design with "{title}" as the hero element in oversized typography —
the price or discount should be the most visually dominant element.
Subtitle "{subtitle}" with time-limit urgency, marked with subtle countdown elements.
Key offer details: {selling_points_formatted} displayed as highlighted tags or badges.
Decorative urgency elements: subtle geometric burst patterns, limited-time ribbons.
Color palette: {primary_color} with attention red/orange accents, high contrast.
Bright punchy lighting, energetic composition.
Brand: "{brand_name}" as a trust anchor at the bottom.
Mood: exciting deal, limited-time urgency, but still premium real estate — not discount-store cheap.
```

**`{title}` 建议值**：限时特惠 总价198万起 / 最后3席 / 首付仅需20万起

**场景关键词**：bold price display, limited-time urgency, attention-grabbing, deal

---

## 七、品牌海报 (brand)

**用途**：开发商品牌形象/项目调性

**模板**：

```
A premium brand image poster for a luxury real estate developer.
Minimalist design with generous negative space, like a high-end magazine ad.
The poster features an elegant {lifestyle_scene} — no people visible,
just beautiful architecture and refined living environment bathed in {lighting}.
A single refined line of text: "{title}" in sophisticated small typography,
positioned with artistic restraint.
Brand logo "{brand_name}" and slogan "{tagline}" at the very bottom,
almost subordinate to the visual.
Color palette: {primary_color} with subtle {secondary_color} accents, {lighting}.
Mood: luxury, sophistication, understated elegance, aspiration.
The image should evoke a feeling rather than convey information.
No bullet points, no price, no call to action — pure brand elevation.
```

**`{title}` 建议值**：少数人的海 / 生活,本该如此 / 为城市立序

**场景关键词**：minimal, premium lifestyle, magazine quality, understated, atmospheric

---

## 提示词变量说明

在 `poster.py` 中按以下优先级填充变量：

1. **项目配置**（`rules/{项目}/rules.md` → `poster:` 段）：`brand_name`, `developer`, `primary_color`, `secondary_color`, `selling_points`, `tagline`
2. **命令行参数**：`--title`, `--subtitle`, `--poster-type`
3. **推导值**：`selling_points_formatted` = selling_points 格式化为 "icon label" 形式；`holiday_colors` 从节日色彩表查找
4. **默认值**：人设视觉风格从 `VISUAL_STYLES`（来自 imager.py）获取
