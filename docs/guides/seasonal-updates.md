# Seasonal Updates Guide

How to update the Zava Seasonal Storefront for different seasons and occasions.

## Table of Contents

- [Overview](#overview)
- [Seasons and Colors](#seasons-and-colors)
- [Triggering Updates](#triggering-updates)
- [What Gets Updated](#what-gets-updated)
- [Manual Updates](#manual-updates)
- [Version Backups](#version-backups)

---

## Overview

The Zava Seasonal Storefront automatically adapts its visual appearance and featured products based on the current season. Each season has:

- A unique **accent color** used in hero banners and product images
- Recommended **featured products** appropriate for the season
- A seasonal **subheadline** message

---

## Seasons and Colors

### Standard Seasons

| Season | Months | Accent Color | Hex | Mood |
|--------|--------|--------------|-----|------|
| Winter | Dec-Feb | Icy Blue | `#A8D5E5` | Cool, crisp |
| Spring | Mar-May | Fresh Green | `#7ED957` | Energetic, renewal |
| Summer | Jun-Aug | Warm Orange | `#FFB347` | Vibrant, peak energy |
| Fall | Sep-Nov | Warm Tan | `#D4A574` | Grounded, preparation |

### Seasonal Products

| Season | Featured Products |
|--------|------------------|
| Winter | Insulated Ski Jacket, Thermal Cycling Jacket, Snow Trail Gloves |
| Spring | Lightweight Running Shoes, Summer Pro Performance Tee, Endurance Cycling Shorts |
| Summer | Summer Pro Performance Tee, Endurance Cycling Shorts, Lightweight Running Shoes |
| Fall | Corporate Training Hoodie, Thermal Cycling Jacket, Team Sports Backpack |

### Seasonal Subheadlines

| Season | Subheadline |
|--------|-------------|
| Winter | "Stay warm. Stay smart." |
| Spring | "Go Ahead. Spring into action." |
| Summer | "Peak performance. Unlimited potential." |
| Fall | "Train smarter. Compete harder." |

### Special Occasions

| Occasion | Accent Color | Hex | Products |
|----------|--------------|-----|----------|
| Football Season | Orange | `#E85D04` | Tee, Backpack, Base Layer |
| Valentine's Day | Coral Red | `#FF6B6B` | Running Shoes, matching sets |

---

## Triggering Updates

### Using the Seasonal Changes Skill

The recommended way to update the storefront:

```bash
# Activate virtual environment
source zava_copilot/bin/activate

# Run the seasonal changes agent
python .github/skills/seasonal-changes/agent.py "Summer 2026"
```

This automatically:
1. Selects the appropriate accent color
2. Generates a new hero banner image
3. Regenerates featured product images
4. Updates `seasonal-config.json`
5. Updates the HTML with new image paths
6. Saves a version backup

### Using the API

```bash
curl -X POST http://localhost:5001/api/season \
  -H "Content-Type: application/json" \
  -d '{"season": "Summer 2026"}'
```

This returns a Server-Sent Events (SSE) stream with real-time progress updates.

### Using the Chat Widget

Type in the storefront chat:
> "Update the storefront for Summer 2026"

---

## What Gets Updated

### Images (Regenerated)

| Asset | Location | Description |
|-------|----------|-------------|
| Hero Banner | `images/hero/{season}-hero.png` | Abstract tech design with seasonal accent |
| Product Images | `images/products/*.png` | 3 featured products with accent color |

### Configuration

**`seasonal-config.json`** is updated with:

```json
{
  "currentSeason": "Summer 2026",
  "accentColor": "#FFB347",
  "headline": "Go Ahead",
  "subheadline": "Peak performance. Unlimited potential.",
  "featuredProducts": [
    "Summer Pro Performance Tee",
    "Endurance Cycling Shorts",
    "Lightweight Running Shoes"
  ],
  "heroImage": "images/hero/summer-2026-hero.png"
}
```

### What Stays the Same

- Website CSS colors (brand colors remain constant)
- Website layout and structure
- Non-featured product images
- The "Go Ahead" headline

---

## Manual Updates

### Update Seasonal Config Only

Edit `zava-storefront/data/seasonal-config.json` directly:

```bash
# Open in editor
code zava-storefront/data/seasonal-config.json
```

### Generate Hero Image Only

```python
# Run from project root
import sys
sys.path.insert(0, '.github/skills/product-image-generator')
from image_gen import generate_hero_image

generate_hero_image(
    season="Summer 2026",
    theme="vibrant, energetic, outdoor training",
    featured_products=["Summer Pro Performance Tee"],
    mood="vibrant",
    seasonal_accent_color="#FFB347"
)
```

### Generate Product Images Only

```python
# Run from project root
import sys
sys.path.insert(0, '.github/skills/product-image-generator')
from image_gen import generate_seasonal_product_images

generate_seasonal_product_images(
    product_names=["Summer Pro Performance Tee", "Endurance Cycling Shorts"],
    seasonal_accent_color="#FFB347"
)
```

---

## Version Backups

Each seasonal update automatically saves a backup.

### Backup Location

```
zava-storefront/versions/{season}/
├── seasonal-config.json
├── hero/
│   └── {season}-hero.png
└── products/
    └── *.png
```

### Manual Backup

```bash
cd zava-storefront
python scripts/save_version.py "Summer 2026"
```

### List Backups

```bash
ls -la zava-storefront/versions/
```

### Restore a Version

```bash
# Copy files back from backup
cp -r zava-storefront/versions/winter-2026/* zava-storefront/
```

---

## Troubleshooting

### Hero Image Has Humans/Text

The image generation prompt explicitly forbids humans and text. If they appear:
1. Regenerate the image
2. Check that prompts haven't been modified

### Wrong Accent Color

Verify the season name matches expected values:
- "Winter 2026" → `#A8D5E5`
- "Spring 2026" → `#7ED957`
- "Summer 2026" → `#FFB347`
- "Fall 2026" → `#D4A574`

### Images Not Updating on Page

1. Clear browser cache
2. Hard refresh (Ctrl+Shift+R)
3. Check image paths in `seasonal-config.json`

---

## See Also

- [Image Generation Guide](image-generation.md)
- [Brand Guidelines](brand-guidelines.md)
- [API Documentation](../api/endpoints.md)
