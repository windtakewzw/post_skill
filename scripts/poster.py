"""Seedream poster generator for real estate promotional posters.

Generates marketing posters via the Seedream API (火山引擎 Ark).
Posters are primarily text2img design tasks — img2img is available as an
option when a reference background image is provided.

Usage:
  python poster.py \
    --poster-type launch \
    --title "耀世开盘" \
    --subtitle "12月28日 盛大开放" \
    --brand-name "悦海天境" \
    --style lifestyle-advisor \
    --selling-points "海景现房,地铁口500米,总价198万起" \
    --output-dir output/test/

Project config (brand colors, logo, etc.) is passed via CLI by the AI agent
after reading rules/{项目}/rules.md — the script does not parse rules files.
"""
import argparse
import base64
import os
import random
import sys
import requests

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

API_ENDPOINT = "https://ark.cn-beijing.volces.com/api/v3/images/generations"

# Size presets using Seedream 5.0 2K resolution as baseline (2048 base).
# Seedream uses "2048x2048" as default; these presets target common aspect ratios.
SIZE_PRESETS = {
    "phone":  "1440x2560",   # 9:16 竖屏 2K，朋友圈主力
    "square": "2048x2048",   # 1:1 正方形 2K
    "print":  "1728x2304",   # 3:4 打印
    "wide":   "2560x1440",   # 16:9 横版 2K
    "story":  "1080x1920",   # 9:16 轻量
    "hq":     "2160x3840",   # 9:16 竖屏 3K，高质量打印
}

SIZE_DESCRIPTIONS = {
    "phone":  "9:16 vertical format for mobile social media",
    "square": "1:1 square format for social media feed",
    "print":  "3:4 vertical format for print and display",
    "wide":   "16:9 horizontal format for banners and covers",
    "story":  "9:16 vertical format, lightweight for stories",
}

VISUAL_STYLES = {
    "investment-advisor": {
        "colors": "cool tones, navy, silver, white, blue-gray",
        "lighting": "bright, clean, professional",
        "atmosphere": "confident, authoritative",
    },
    "lifestyle-advisor": {
        "colors": "warm tones, beige, wood, gold, sage green",
        "lighting": "soft natural light, golden hour",
        "atmosphere": "warm, inviting, serene",
    },
    "family-advisor": {
        "colors": "neutral tones, warm gray, light blue, soft green",
        "lighting": "diffused natural light",
        "atmosphere": "cozy, safe, practical",
    },
}

HOLIDAY_CONFIG = {
    "spring-festival": {
        "colors": "red, gold, warm cream",
        "visual": "lanterns, plum blossoms, paper-cut patterns, warm festive glow",
    },
    "mid-autumn": {
        "colors": "deep blue, gold, warm amber",
        "visual": "full moon, osmanthus flowers, lanterns, reunion motifs",
    },
    "national-day": {
        "colors": "red, gold, white",
        "visual": "flags, fireworks, celebratory ribbons, majestic",
    },
    "new-year": {
        "colors": "champagne gold, silver, white",
        "visual": "fireworks, countdown elements, sparkles, elegant celebration",
    },
    "dragon-boat": {
        "colors": "emerald green, gold, cream",
        "visual": "bamboo leaves, rice dumplings, dragon boat motifs, fresh",
    },
    "qixi": {
        "colors": "rose pink, soft gold, cream",
        "visual": "magpie bridge, starry sky, subtle romantic elements",
    },
}

# Seedream 5.0 does not support negative_prompt as a separate parameter.
# Quality constraints are embedded in the positive prompt instead.
# Poster prompts already include quality/style directives.
DEFAULT_MODEL = "doubao-seedream-5-0-260128"

# ---------------------------------------------------------------------------
# Prompt builders — one function per poster type
# ---------------------------------------------------------------------------


def _fmt_points(points_str):
    """Format comma-separated selling points into icon-labeled description."""
    if not points_str:
        return ""
    points = [p.strip() for p in points_str.split(",") if p.strip()]
    icons = ["📍", "🏠", "💰", "✨", "🎯", "🏫", "🚇", "🌊"]
    parts = []
    for i, pt in enumerate(points[:6]):
        icon = icons[i % len(icons)]
        parts.append(f"{icon} {pt}")
    return ", ".join(parts)


def _scene_for_style(style_key, poster_type):
    """Return a visual scene description matching the style and poster type."""
    scenes = {
        "investment-advisor": {
            "default": "a modern architectural tower with glass facade against a city skyline at blue hour",
        },
        "lifestyle-advisor": {
            "default": "a serene coastal villa with ocean view, golden sunset light through palm trees",
        },
        "family-advisor": {
            "default": "a warm family community with tree-lined paths, children playing, soft morning light",
        },
    }
    style_scenes = scenes.get(style_key, scenes["lifestyle-advisor"])
    return style_scenes.get("default", style_scenes["default"])


def build_launch_prompt(title, subtitle, brand_name, developer, points_fmt,
                        primary, secondary, style, size_desc):
    """Build prompt for 开盘海报."""
    scene = _scene_for_style(style, "launch")
    return (
        f"A grand opening real estate poster for a new property launch. "
        f"The poster features {scene} with golden light rays "
        f"and elegant decorative elements suggesting celebration and prestige. "
        f'Large bold Chinese title "{title}" positioned in the upper center, '
        f"in luxurious gold display typography. "
        f'Subtitle "{subtitle}" showing date and event name below the title. '
        f"Key highlights displayed as elegant icons with short labels: {points_fmt}. "
        f'Brand logo area at the bottom with "{brand_name}" '
        f'and developer name "{developer}". '
        f"Color palette: {primary} with rich gold accents, dramatic warm lighting. "
        f"Premium atmosphere with subtle red and gold ceremonial elements. "
        f"Mood: grand, prestigious, momentous. Fine paper texture with gold foil effect. "
        f"{size_desc}. Professional real estate marketing poster."
    )


def build_hot_sales_prompt(title, subtitle, brand_name, points_fmt,
                           primary, secondary, style, size_desc):
    """Build prompt for 热销海报."""
    return (
        f"A real estate hot-sales announcement poster celebrating sales achievement. "
        f'Bold numerical display "{title}" as the main visual focus, '
        f"in oversized impactful typography with red and gold highlights. "
        f"The sales number should be the single most prominent element. "
        f'Subtitle "{subtitle}" adding context below in smaller text. '
        f"Decorative elements: subtle celebration particles, geometric accent lines, "
        f"a sense of urgency and excitement. "
        f"Supporting badges: {points_fmt}. "
        f'Brand: "{brand_name}" logo at bottom. '
        f"Color palette: {primary}, red accents, gold highlights, bright clean lighting. "
        f"Mood: energetic, exciting, urgent, celebratory. Bold and modern. "
        f"{size_desc}. Professional real estate marketing poster."
    )


def build_value_prompt(title, subtitle, brand_name, points_fmt,
                       primary, secondary, style, size_desc):
    """Build prompt for 价值海报."""
    scene = _scene_for_style(style, "value")
    return (
        f"A clean and elegant real estate value-proposition poster. "
        f"The poster uses an infographic-inspired layout to present key selling points. "
        f"Main visual: {scene} — refined photography-like image "
        f"with beautiful natural lighting as the background. "
        f'Large elegant Chinese title "{title}" at the top, clean modern typography. '
        f"Key value points displayed with minimalist icons: {points_fmt}. "
        f'Brand: "{brand_name}" at the bottom, understated and premium. '
        f"Color palette: {primary} and {secondary}, bright clean lighting with soft shadows. "
        f"Mood: professional, trustworthy, premium but not flashy. "
        f"Subtle geometric lines frame the content. Magazine editorial quality. "
        f"{size_desc}. Professional real estate marketing poster."
    )


def build_holiday_prompt(title, subtitle, brand_name, tagline, holiday,
                         primary, secondary, style, size_desc):
    """Build prompt for 节日海报."""
    hc = HOLIDAY_CONFIG.get(holiday, HOLIDAY_CONFIG["spring-festival"])
    return (
        f"A warm festive holiday greeting poster for a real estate brand. "
        f"The poster blends holiday elements with subtle property branding — "
        f"{hc['visual']} naturally integrated into an elegant composition. "
        f'Greeting text "{title}" as the main headline, in warm festive typography. '
        f'Subtitle "{subtitle}" with holiday wishes and brand name. '
        f"Not overly commercial — the holiday mood comes first, branding is subtle. "
        f"Color palette: {hc['colors']}, warm and inviting lighting. "
        f"Soft bokeh or seasonal atmospheric effects. "
        f'Brand: "{brand_name}" logo discreetly placed, with slogan "{tagline}". '
        f"Mood: warm, sincere, festive but tasteful. Not a hard-sell advertisement. "
        f"{size_desc}."
    )


def build_floorplan_prompt(title, subtitle, brand_name, points_fmt,
                           primary, secondary, style, size_desc):
    """Build prompt for 户型海报."""
    return (
        f"An architectural-inspired real estate poster showcasing a premium apartment. "
        f"The composition balances clean architectural line drawing aesthetics "
        f"with elegant lifestyle imagery — a modern living room with natural light. "
        f'Large refined Chinese title "{title}" in sophisticated typography. '
        f"Layout details displayed as elegant labels: {points_fmt}, "
        f"each with a clean geometric icon. "
        f"Color palette: {primary} with warm neutral tones, architectural blue-gray accents. "
        f"Bright diffused natural light, clean lines, uncluttered composition. "
        f'Brand: "{brand_name}" at the bottom. '
        f"Mood: sophisticated, architectural, aspirational. Like a design magazine spread. "
        f"{size_desc}. Professional real estate marketing poster."
    )


def build_promotion_prompt(title, subtitle, brand_name, points_fmt,
                           primary, secondary, style, size_desc):
    """Build prompt for 优惠海报."""
    return (
        f"An attention-grabbing real estate promotion poster announcing a limited-time offer. "
        f'Bold price-focused design with "{title}" as the hero element '
        f"in oversized typography — the price or discount is the most visually dominant element. "
        f'Subtitle "{subtitle}" with time-limit urgency, marked with subtle countdown elements. '
        f"Key offer details displayed as highlighted tags or badges: {points_fmt}. "
        f"Decorative urgency elements: subtle geometric burst patterns, limited-time ribbons. "
        f"Color palette: {primary} with attention red/orange accents, high contrast. "
        f"Bright punchy lighting, energetic composition. "
        f'Brand: "{brand_name}" as a trust anchor at the bottom. '
        f"Mood: exciting deal, limited-time urgency, "
        f"but still premium real estate — not discount-store cheap. "
        f"{size_desc}. Professional real estate marketing poster."
    )


def build_brand_prompt(title, subtitle, brand_name, developer, tagline,
                       primary, secondary, style, size_desc):
    """Build prompt for 品牌海报."""
    scene = _scene_for_style(style, "brand")
    sty = VISUAL_STYLES.get(style, VISUAL_STYLES["lifestyle-advisor"])
    return (
        f"A premium brand image poster for a luxury real estate developer. "
        f"Minimalist design with generous negative space, like a high-end magazine ad. "
        f"The poster features {scene} — no people visible, "
        f"just beautiful architecture and refined living environment "
        f"bathed in {sty['lighting']}. "
        f'A single refined line of text: "{title}" in sophisticated small typography, '
        f"positioned with artistic restraint. "
        f'"{subtitle}" as a subtle secondary line. '
        f'Brand "{brand_name}" and slogan "{tagline}" at the very bottom, '
        f"almost subordinate to the visual. "
        f"Color palette: {primary} with subtle {secondary} accents. "
        f"Mood: luxury, sophistication, understated elegance, aspiration. "
        f"The image should evoke a feeling rather than convey information. "
        f"No bullet points, no price, no call to action — pure brand elevation. "
        f"{size_desc}."
    )


# Map poster types to their prompt builders
PROMPT_BUILDERS = {
    "launch":     build_launch_prompt,
    "hot-sales":  build_hot_sales_prompt,
    "value":      build_value_prompt,
    "holiday":    build_holiday_prompt,
    "floorplan":  build_floorplan_prompt,
    "promotion":  build_promotion_prompt,
    "brand":      build_brand_prompt,
}

# ---------------------------------------------------------------------------
# API helpers
# ---------------------------------------------------------------------------


def call_seedream(api_key, model, prompt, size, ref_image_path=None,
                  watermark=False, output_format="jpeg"):
    """Call Seedream 5.0 API. Returns (image_bytes, error_string).

    Uses the current Seedream API parameter set:
    - image (replaces init_image): reference image for img2img
    - watermark: whether to add "AI生成" watermark (default False for posters)
    - output_format: jpeg or png (png only on 5.0 lite)

    Deprecated params NOT sent: negative_prompt, scale, ddim_steps, strength
    (these are either removed or handled internally by Seedream 5.0).
    """
    payload = {
        "model": model,
        "prompt": prompt,
        "size": size,
        "watermark": watermark,
        "output_format": output_format,
        "response_format": "url",
    }

    if ref_image_path and os.path.isfile(ref_image_path):
        with open(ref_image_path, "rb") as f:
            img_b64 = base64.b64encode(f.read()).decode("utf-8")
        ext = os.path.splitext(ref_image_path)[1].lower()
        mime = "image/" + ("jpeg" if ext in (".jpg", ".jpeg") else ext.lstrip("."))
        payload["image"] = f"data:{mime};base64,{img_b64}"

    try:
        resp = requests.post(
            API_ENDPOINT,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json=payload,
            timeout=120,
        )
        data = resp.json()
    except Exception as e:
        return None, str(e)

    if data.get("code") != 0:
        return None, f"API error (code={data.get('code')}): {data.get('message', data)}"

    try:
        # Seedream 5.0 response: data[].url (not image_urls)
        url = data["data"][0]["url"]
        img_data = requests.get(url, timeout=60).content
        return img_data, None
    except Exception as e:
        return None, f"Download error: {e}"


def compliance_label(poster_type, has_ref_image):
    """Determine the compliance label for a poster."""
    if has_ref_image:
        return "效果图仅供参考"
    return "概念示意图，以实际为准"


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def generate(args):
    api_key = args.api_key or os.environ.get("SEEDREAM_API_KEY", "")
    if not api_key:
        print("Error: SEEDREAM_API_KEY not set. Use --api-key or set the env var.")
        sys.exit(1)

    style = args.style
    if style not in VISUAL_STYLES:
        print(f"Warning: unknown style '{style}', falling back to lifestyle-advisor")
        style = "lifestyle-advisor"

    size_str = SIZE_PRESETS.get(args.size, SIZE_PRESETS["phone"])
    size_desc = SIZE_DESCRIPTIONS.get(args.size, SIZE_DESCRIPTIONS["phone"])

    points_fmt = _fmt_points(args.selling_points or "")

    builder = PROMPT_BUILDERS.get(args.poster_type)
    if not builder:
        valid = ", ".join(PROMPT_BUILDERS)
        print(f"Error: unknown poster type '{args.poster_type}'. Valid: {valid}")
        sys.exit(1)

    # Build the prompt — holiday type needs extra 'holiday' kwarg
    if args.poster_type == "holiday":
        prompt = builder(
            args.title, args.subtitle, args.brand_name, args.tagline,
            args.holiday, args.primary_color, args.secondary_color, style, size_desc,
        )
    elif args.poster_type == "brand":
        prompt = builder(
            args.title, args.subtitle, args.brand_name, args.developer,
            args.tagline, args.primary_color, args.secondary_color, style, size_desc,
        )
    else:
        prompt = builder(
            args.title, args.subtitle, args.brand_name, args.developer,
            points_fmt, args.primary_color, args.secondary_color, style, size_desc,
        )

    os.makedirs(args.output_dir, exist_ok=True)
    has_ref = bool(args.ref_image and os.path.isfile(args.ref_image))
    label = compliance_label(args.poster_type, has_ref)

    count = max(1, min(args.count, 10))  # cap at 10 per run
    for i in range(1, count + 1):
        # Slight seed variation for multiple posters
        varied_prompt = prompt
        if count > 1:
            varied_prompt += (
                f" Variation {i}: slightly different composition, "
                f"seed variation for diversity."
            )

        print(f"  Generating poster {i}/{count} ({args.poster_type} | "
              f"{'img2img' if has_ref else 'text2img'} | {args.size})...")

        img_bytes, err = call_seedream(
            api_key, args.model, varied_prompt, size_str,
            ref_image_path=args.ref_image if i == 1 else None,
        )

        if err:
            print(f"  Error on poster {i}: {err}")
            continue

        fname = f"poster-{i:02d}.jpg"
        out_path = os.path.join(args.output_dir, fname)
        with open(out_path, "wb") as f:
            f.write(img_bytes)

        label_str = f" [标注: {label}]" if label else ""
        print(f"  {fname} saved{label_str}")

    print(f"Done. {count} poster(s) → {args.output_dir}")


def main():
    p = argparse.ArgumentParser(
        description="Generate real estate promotional posters via Seedream API",
    )
    # Required
    p.add_argument("--poster-type", required=True,
                   choices=list(PROMPT_BUILDERS),
                   help="Poster type: launch, hot-sales, value, holiday, "
                        "floorplan, promotion, brand")
    p.add_argument("--title", required=True,
                   help="Main title text (Chinese), e.g. '耀世开盘'")
    p.add_argument("--brand-name", required=True,
                   help="Project/brand name, e.g. '悦海天境'")
    p.add_argument("--output-dir", required=True,
                   help="Output directory for generated posters")

    # Optional content
    p.add_argument("--subtitle", default="",
                   help="Subtitle or date text")
    p.add_argument("--developer", default="",
                   help="Developer company name")
    p.add_argument("--selling-points", default="",
                   help="Comma-separated selling points, "
                        "e.g. '海景现房,地铁口500米'")
    p.add_argument("--tagline", default="",
                   help="Brand tagline/slogan")

    # Style
    p.add_argument("--style", default="lifestyle-advisor",
                   choices=list(VISUAL_STYLES),
                   help="Persona style → visual style mapping")
    p.add_argument("--primary-color", default="#1a3a5c",
                   help="Brand primary color (hex)")
    p.add_argument("--secondary-color", default="#c9a96e",
                   help="Brand secondary/accent color (hex)")

    # Holiday (only for poster-type=holiday)
    p.add_argument("--holiday", default="spring-festival",
                   choices=list(HOLIDAY_CONFIG),
                   help="Holiday name for holiday poster type")

    # Sizing
    p.add_argument("--size", default="phone",
                   choices=list(SIZE_PRESETS),
                   help="Output size preset (default: phone = 9:16)")

    # Image reference
    p.add_argument("--ref-image", default=None,
                   help="Path to reference image for img2img mode")

    # Generation
    p.add_argument("--count", type=int, default=1,
                   help="Number of posters to generate (max 10)")
    p.add_argument("--model", default=DEFAULT_MODEL,
                   help=f"Seedream model ID (default: {DEFAULT_MODEL})")
    p.add_argument("--api-key", default=None,
                   help="Seedream API key (or set SEEDREAM_API_KEY env var)")

    generate(p.parse_args())


if __name__ == "__main__":
    main()
