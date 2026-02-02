# Image Generation Guide

Complete guide to generating AI-powered hero banners and product images for the Zava Seasonal Storefront.

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Hero Banner Generation](#hero-banner-generation)
- [Product Image Generation](#product-image-generation)
- [Seasonal Product Updates](#seasonal-product-updates)
- [Best Practices](#best-practices)
- [Troubleshooting](#troubleshooting)

---

## Overview

The Zava Storefront uses Azure OpenAI (DALL-E 3) to generate:
1. **Hero Banners** - Abstract tech compositions with seasonal accents
2. **Product Images** - Individual product photos with seasonal lighting

All images are generated following strict brand guidelines to ensure consistency.

---

## Prerequisites

- Python 3.11+ environment
- Azure OpenAI access with DALL-E 3 deployment
- Virtual environment activated: `source zava_copilot/bin/activate`
- Environment variables configured (see [Setup Guide](../setup.md))

**Required Azure Deployments:**
- `gpt-image-1` - DALL-E 3 for image generation
- `gpt-4.1-mini` - GPT-4.1 for orchestration

---

## Hero Banner Generation

### Automatic Generation (Recommended)

Use the seasonal-changes skill to automatically generate hero banners:

```bash
source zava_copilot/bin/activate
python .github/skills/seasonal-changes/agent.py "Summer 2026"
```

This handles everything automatically including seasonal color selection.

### Manual Generation

For more control, generate hero images directly:

```python
# From project root
import sys
sys.path.insert(0, '.github/skills/seasonal-changes')
from image_gen import generate_hero_image

generate_hero_image(
    season="Summer 2026",
    theme="vibrant, energetic, outdoor training",
    featured_products=["Summer Pro Performance Tee", "Endurance Cycling Shorts"],
    mood="vibrant",
    seasonal_accent_color="#FFB347",
    output_path="zava-storefront/images/hero/summer-2026-hero.png"
)
```

### Hero Image Parameters

| Parameter | Type | Description | Example |
|-----------|------|-------------|---------|
| `season` | string | Season name | "Summer 2026" |
| `theme` | string | Visual theme keywords | "vibrant, energetic" |
| `featured_products` | list | Product names for context | ["Summer Pro Performance Tee"] |
| `mood` | string | Overall mood/feeling | "vibrant" |
| `seasonal_accent_color` | string | Hex color code | "#FFB347" |
| `output_path` | string | Where to save image | "images/hero/..." |

### Hero Image Requirements

**CRITICAL - Must Follow:**

✅ **Always Include:**
- Abstract athletic/tech composition
- Flowing fabric textures
- Smart fiber mesh patterns
- Dynamic motion lines suggesting speed
- Seasonal accent color PROMINENTLY visible
- Dark left side (30%) for text overlay
- Premium, tech-forward aesthetic
- High resolution (1920x800px)

❌ **Never Include:**
- NO humans, people, faces, or athletes
- NO text, words, letters, or typography
- NO logos or brand marks
- NO cluttered backgrounds
- NO literal product representations

### Seasonal Themes

| Season | Theme | Mood | Color |
|--------|-------|------|-------|
| Winter | Cold weather performance | Cool, crisp | #A8D5E5 (Icy Blue) |
| Spring | Fresh energy, renewal | Energetic | #7ED957 (Fresh Green) |
| Summer | Peak performance | Vibrant, intense | #FFB347 (Warm Orange) |
| Fall | Training season prep | Grounded, focused | #D4A574 (Warm Tan) |

---

## Product Image Generation

### Generate Single Product Image

```python
import sys
sys.path.insert(0, '.github/skills/product-image-generator')
from image_gen import generate_product_image

generate_product_image(
    product_name="Summer Pro Performance Tee",
    category="Tops",
    seasonal_accent_color="#FFB347",
    output_path="zava-storefront/images/products/pro-performance-tee.png"
)
```

### Product Image Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `product_name` | string | Full product name |
| `category` | string | Product category |
| `seasonal_accent_color` | string | Hex color for lighting |
| `output_path` | string | Save location |

### Product Categories

| Category | Examples |
|----------|----------|
| Tops | Tee, Hoodie, Tank, Base Layer |
| Bottoms | Shorts, Leggings |
| Outerwear | Jacket, Vest |
| Footwear | Running Shoes, Trail Shoes |
| Accessories | Backpack, Gloves, Hat |

---

## Seasonal Product Updates

### Bulk Product Image Generation

Generate multiple product images with matching seasonal accent:

```python
import sys
sys.path.insert(0, '.github/skills/seasonal-changes')
from image_gen import generate_seasonal_product_images

# Generate 3 products for Summer
generate_seasonal_product_images(
    product_names=[
        "Summer Pro Performance Tee",
        "Endurance Cycling Shorts",
        "Lightweight Running Shoes"
    ],
    seasonal_accent_color="#FFB347"
)
```

This function:
1. Loads product details from `products.json`
2. Checks if images already exist (skips if present)
3. Generates missing images with seasonal accent
4. Saves to `zava-storefront/images/products/`

### Using the Seasonal Changes Skill

The easiest way to update all seasonal images:

```bash
source zava_copilot/bin/activate
python .github/skills/seasonal-changes/agent.py "Summer 2026"
```

This automatically:
- ✅ Selects seasonal accent color
- ✅ Generates hero banner
- ✅ Regenerates 3 featured product images
- ✅ Updates configuration
- ✅ Saves version backup

---

## Best Practices

### 1. Always Use Seasonal Accent Colors

```python
# Correct - use predefined seasonal colors
seasonal_colors = {
    "winter": "#A8D5E5",
    "spring": "#7ED957",
    "summer": "#FFB347",
    "fall": "#D4A574"
}
```

### 2. Check Existing Images

Before generating, check if image already exists:

```python
from pathlib import Path

image_path = Path("zava-storefront/images/products/product-name.png")
if not image_path.exists():
    generate_product_image(...)
else:
    print("Image already exists, skipping...")
```

### 3. Validate Generated Images

After generation, verify:
- ✅ Image follows brand guidelines
- ✅ Seasonal accent color is visible
- ✅ No prohibited elements (humans, text)
- ✅ Image quality is high
- ✅ File size is reasonable (<500KB for hero, <200KB for products)

### 4. Use Descriptive Themes

```python
# Good - specific, descriptive
theme="vibrant sunset orange flowing fabrics, athletic tech patterns"

# Bad - vague
theme="nice looking stuff"
```

### 5. Save Version Backups

Always backup before regenerating:

```bash
cd zava-storefront
python scripts/save_version.py "Winter 2026 Backup"
```

---

## Image Specifications

### Hero Banners

| Property | Value |
|----------|-------|
| Dimensions | 1920x800px |
| Format | PNG |
| Max File Size | 500KB |
| Color Space | sRGB |
| Aspect Ratio | 2.4:1 |

### Product Images

| Property | Value |
|----------|-------|
| Dimensions | 800x800px |
| Format | PNG |
| Max File Size | 200KB |
| Color Space | sRGB |
| Aspect Ratio | 1:1 (Square) |
| Background | Transparent or neutral |

---

## Troubleshooting

### Issue: Image Generation Fails

**Possible Causes:**
1. Azure OpenAI credentials not configured
2. DALL-E 3 deployment not available
3. Rate limits exceeded
4. Network connectivity issues

**Solutions:**
```bash
# Check environment variables
echo $AZURE_OPENAI_ENDPOINT
echo $AZURE_OPENAI_API_KEY

# Re-authenticate with Azure
az login

# Check deployment status
az cognitiveservices account deployment list \
  --name your-resource-name \
  --resource-group your-resource-group
```

### Issue: Generated Image Contains Humans

The prompt explicitly forbids humans, but AI may occasionally include them.

**Solution:**
1. Regenerate the image
2. Verify prompts in `image_gen.py` haven't been modified
3. If persistent, adjust the negative prompt

### Issue: Seasonal Color Not Visible

**Solution:**
- Increase emphasis in the prompt: "VIBRANT [color] accent PROMINENTLY visible"
- Try regenerating with different mood keywords
- Verify correct hex color is passed

### Issue: Image Quality Too Low

**Solutions:**
```python
# Use high quality parameter (if available in API)
generate_hero_image(
    ...,
    quality="hd"  # Request high-definition
)

# Or regenerate until satisfactory
```

### Issue: File Size Too Large

**Solutions:**
```bash
# Compress PNG without quality loss
pngquant zava-storefront/images/hero/summer-2026-hero.png --force --output output.png

# Or use ImageMagick
convert input.png -quality 85 output.png
```

---

## Advanced Usage

### Custom Seasonal Colors

For special occasions, use custom colors:

```python
# Football Season
generate_hero_image(
    season="Football Season 2026",
    theme="competitive, intense, game day energy",
    featured_products=["Summer Pro Performance Tee", "Team Sports Backpack"],
    mood="intense",
    seasonal_accent_color="#E85D04",  # Orange
    output_path="zava-storefront/images/hero/football-season-2026-hero.png"
)
```

### Batch Generation Script

```python
# generate_all_products.py
import sys
sys.path.insert(0, '.github/skills/product-image-generator')
from image_gen import generate_product_image
import json

# Load product catalog
with open('zava-storefront/data/products.json') as f:
    products = json.load(f)

# Generate all product images
for product in products:
    generate_product_image(
        product_name=product['name'],
        category=product['category'],
        seasonal_accent_color="#9EC9D9",  # Brand light blue
        output_path=f"zava-storefront/images/products/{product['imagePath'].split('/')[-1]}"
    )
```

---

## See Also

- [Brand Guidelines](brand-guidelines.md) - Image requirements
- [Seasonal Updates Guide](seasonal-updates.md) - Full seasonal workflow
- [Setup Guide](../setup.md) - Azure OpenAI configuration
- [API Documentation](../api/endpoints.md) - Integration options

---

## Image Generation Checklist

Before considering images complete:

- [ ] Hero banner generated with correct seasonal accent
- [ ] No humans, faces, or text in hero banner
- [ ] Dark left side for text overlay present
- [ ] Featured product images generated
- [ ] Seasonal accent color visible in all images
- [ ] Image files under size limits
- [ ] Images follow brand guidelines
- [ ] Version backup created
- [ ] Configuration updated with new paths
- [ ] Images verified in browser preview
