"""
Seasonal Changes Skill Agent
Updates Zava Seasonal Storefront based on seasonal themes and marketing requests.

Workflow:
1. Research seasonal trends → extract accent color
2. Generate hero image with seasonal accent color
3. Regenerate only seasonal product images with matching accent color
4. Update seasonal-config.json
"""
import asyncio
import json
import logging
import os
import sys
import time
from datetime import datetime
from pathlib import Path

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    stream=sys.stderr
)
logger = logging.getLogger(__name__)

# Directories
PROJECT_ROOT = Path(__file__).parent.parent.parent.parent
STOREFRONT_DIR = PROJECT_ROOT / "zava-storefront"
DATA_DIR = STOREFRONT_DIR / "data"
IMAGES_DIR = STOREFRONT_DIR / "images"
HERO_IMAGES_DIR = IMAGES_DIR / "hero"
TREND_REPORTS_DIR = DATA_DIR / "trend-reports"

# Ensure directories exist
DATA_DIR.mkdir(parents=True, exist_ok=True)
HERO_IMAGES_DIR.mkdir(parents=True, exist_ok=True)
TREND_REPORTS_DIR.mkdir(parents=True, exist_ok=True)

BRAND_GUIDE_PATH = PROJECT_ROOT / ".github" / "zava-brand-guide.md"
PRODUCTS_PATH = DATA_DIR / "products.json"
SEASONAL_CONFIG_PATH = DATA_DIR / "seasonal-config.json"

# Add project root to path for imports
sys.path.insert(0, str(PROJECT_ROOT))

# Zava brand colors (consistent across all seasons)
ZAVA_BRAND_COLORS = {
    "black": "#0A0C0C",
    "white": "#FFFFFF",
    "light_blue": "#9EC9D9",
    "slate": "#183D4C",
}

# Seasonal accent colors that complement the brand
SEASONAL_ACCENT_COLORS = {
    "winter": "#A8D5E5",    # Icy blue - cool, crisp
    "spring": "#7ED957",    # Fresh green - energetic, renewal
    "summer": "#FFD700",    # Gold - bright summer sunshine
    "fall": "#D4A574",      # Warm tan - earthy, training
    "football": "#C41E3A",  # Team red - competitive
    "gameday": "#2E7D32",   # Pitch green - match day energy
    "valentine": "#FF6B9D", # Pink - partner fitness
    "newyear": "#FFD700",   # Gold - fresh start
}

# Seasonal product recommendations
# "featured" = hero section (3 products)
# "products" = full highlight grid (up to 8 products)
SEASONAL_PRODUCTS = {
    "winter": {
        "featured": ["Insulated Ski Jacket", "Thermal Cycling Jacket", "Snow Trail Gloves"],
        "products": [
            "Insulated Ski Jacket",
            "Thermal Cycling Jacket",
            "Snow Trail Gloves",
            "Corporate Training Hoodie",
            "All-Weather Base Layer",
            "Team Sports Backpack"
        ],
        "mood": "cozy",
        "subheadline": "Stay warm. Stay smart."
    },
    "spring": {
        "featured": ["Lightweight Running Shoes", "Summer Pro Performance Tee", "Endurance Cycling Shorts"],
        "products": [
            "Lightweight Running Shoes",
            "Summer Pro Performance Tee",
            "Endurance Cycling Shorts",
            "Corporate Training Hoodie",
            "Team Sports Backpack",
            "All-Weather Base Layer"
        ],
        "mood": "energetic",
        "subheadline": "Go Ahead. Spring into action."
    },
    "summer": {
        "featured": ["Summer Pro Performance Tee", "Endurance Cycling Shorts", "Lightweight Running Shoes"],
        "products": [
            "Summer Pro Performance Tee",
            "Endurance Cycling Shorts",
            "Lightweight Running Shoes",
            "Team Sports Backpack",
            "All-Weather Base Layer",
            "Corporate Training Hoodie"
        ],
        "mood": "vibrant",
        "subheadline": "Peak performance. Unlimited potential."
    },
    "fall": {
        "featured": ["Corporate Training Hoodie", "Thermal Cycling Jacket", "Team Sports Backpack"],
        "products": [
            "Corporate Training Hoodie",
            "Thermal Cycling Jacket",
            "Team Sports Backpack",
            "Insulated Ski Jacket",
            "Snow Trail Gloves",
            "All-Weather Base Layer"
        ],
        "mood": "competitive",
        "subheadline": "Train smarter. Compete harder."
    },
    "gameday": {
        "featured": ["Corporate Training Hoodie", "Summer Pro Performance Tee", "Team Sports Backpack"],
        "products": [
            "Corporate Training Hoodie",
            "Summer Pro Performance Tee",
            "Team Sports Backpack",
            "Lightweight Running Shoes",
            "Endurance Cycling Shorts",
            "All-Weather Base Layer"
        ],
        "mood": "competitive",
        "subheadline": "Train like game day. Perform when it matters."
    },
}


def load_brand_guide() -> str:
    """Load Zava brand guidelines."""
    if BRAND_GUIDE_PATH.exists():
        return BRAND_GUIDE_PATH.read_text()
    return ""


def load_products() -> list:
    """Load product catalog."""
    if PRODUCTS_PATH.exists():
        return json.loads(PRODUCTS_PATH.read_text())
    return []


def load_seasonal_config() -> dict:
    """Load current seasonal configuration."""
    if SEASONAL_CONFIG_PATH.exists():
        return json.loads(SEASONAL_CONFIG_PATH.read_text())
    return {}


def save_trend_report(season: str, accent_color: str, trends_summary: str) -> str:
    """Save trend report to file."""
    safe_name = season.lower().replace(" ", "-")
    report_path = TREND_REPORTS_DIR / f"{safe_name}-trends.md"
    
    content = f"""# Seasonal Design Trends - {season}

Generated: {datetime.now().strftime("%Y-%m-%d %H:%M")}

## Seasonal Accent Color
**{accent_color}** - Selected to complement Zava brand colors while evoking the seasonal mood.

## Zava Brand Colors (Consistent)
- Black: {ZAVA_BRAND_COLORS['black']}
- Slate: {ZAVA_BRAND_COLORS['slate']}
- Light Blue: {ZAVA_BRAND_COLORS['light_blue']}
- White: {ZAVA_BRAND_COLORS['white']}

## Trend Research
{trends_summary}

## Application
- Hero banner: Uses seasonal accent ({accent_color}) for rim lighting and highlights
- Product images: Regenerated with matching accent color for visual cohesion
- Website UI: Remains consistent with Zava brand colors
"""
    report_path.write_text(content)
    return str(report_path)


def update_seasonal_config(config: dict) -> str:
    """Update seasonal configuration file."""
    config["lastUpdated"] = datetime.now().strftime("%Y-%m-%d")
    SEASONAL_CONFIG_PATH.write_text(json.dumps(config, indent=2))
    return str(SEASONAL_CONFIG_PATH)


def get_seasonal_products(season_key: str) -> dict:
    """Get product recommendations for a season."""
    return SEASONAL_PRODUCTS.get(season_key, SEASONAL_PRODUCTS["summer"])


def run_seasonal_update(season: str, theme_keywords: str = None) -> dict:
    """
    Run the full seasonal update workflow.
    
    Args:
        season: Season name (e.g., "Summer 2026", "Winter", "Football Season")
        theme_keywords: Optional additional theme keywords
    
    Returns:
        dict with results of each step
    """
    # Import from same directory (works when run directly)
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).parent))
    from image_gen import generate_hero_image, generate_seasonal_product_images
    
    results = {
        "season": season,
        "steps": {}
    }
    
    # Normalize season to key
    season_lower = season.lower().replace(" ", "")
    season_key = None
    
    # Check for exact or partial matches
    for key in SEASONAL_PRODUCTS.keys():
        if key in season_lower or season_lower in key:
            season_key = key
            break
    
    if not season_key:
        # Default based on keywords
        if any(word in season_lower for word in ["football", "gameday", "matchday"]):
            season_key = "gameday"
        elif any(word in season_lower for word in ["valentine", "love"]):
            season_key = "spring"
        elif any(word in season_lower for word in ["newyear", "resolution"]):
            season_key = "winter"
        else:
            season_key = "summer"  # Default
    
    print(f"\n{'='*60}")
    print(f"SEASONAL UPDATE: {season}")
    print(f"Season key: {season_key}")
    print('='*60)
    
    # Step 1: Get seasonal accent color
    accent_color = SEASONAL_ACCENT_COLORS.get(season_key, SEASONAL_ACCENT_COLORS["summer"])
    print(f"\n✅ Step 1: Seasonal accent color: {accent_color}")
    results["steps"]["accent_color"] = accent_color
    
    # Step 2: Get seasonal product recommendations
    seasonal_info = get_seasonal_products(season_key)
    featured_products = seasonal_info["featured"]
    highlight_products = seasonal_info["products"]
    mood = seasonal_info["mood"]
    subheadline = seasonal_info["subheadline"]
    
    print(f"✅ Step 2: Selected products:")
    print(f"   Hero: {', '.join(featured_products)}")
    print(f"   Highlights: {', '.join(highlight_products)}")
    results["steps"]["featured_products"] = featured_products
    results["steps"]["highlight_products"] = highlight_products
    
    # Step 3: Save trend report
    trends_summary = f"""
### Season: {season_key.title()}
- **Mood**: {mood}
- **Theme**: {theme_keywords or f'{season_key} athletic performance'}
- **Accent Color Rationale**: {accent_color} selected to evoke {mood} energy while complementing Zava's tech-forward brand identity.

### Design Direction
- Hero banner features dynamic {season_key} athletic imagery
- Accent color ({accent_color}) used for rim lighting and tech glow effects
- Hero products: {', '.join(featured_products)}
- Highlight products: {', '.join(highlight_products)}
"""
    report_path = save_trend_report(season, accent_color, trends_summary)
    print(f"✅ Step 3: Trend report saved: {report_path}")
    results["steps"]["trend_report"] = report_path
    
    # Step 4: Generate hero image with seasonal accent
    print(f"\n🎨 Step 4: Generating hero banner with accent color {accent_color}...")
    safe_season = season.lower().replace(" ", "-")
    hero_path = f"zava-storefront/images/hero/{safe_season}-hero.png"
    
    hero_result = generate_hero_image(
        season=season,
        theme=theme_keywords or f"{mood}, {season_key} athletic performance",
        featured_products=featured_products,
        mood=mood,
        seasonal_accent_color=accent_color,
        output_path=hero_path
    )
    
    if hero_result.get("success"):
        print(f"✅ Hero banner saved: {hero_path}")
        results["steps"]["hero_image"] = hero_path
    else:
        print(f"❌ Hero generation failed: {hero_result.get('error')}")
        results["steps"]["hero_image"] = {"error": hero_result.get("error")}
    
    # Step 5: Generate seasonal product images with matching accent
    print(f"\n🎨 Step 5: Generating product images with accent color {accent_color}...")
    products_result = generate_seasonal_product_images(
        product_names=featured_products,
        seasonal_accent_color=accent_color,
        products_json_path=str(PRODUCTS_PATH)
    )
    
    results["steps"]["product_images"] = {
        "total": products_result.get("total"),
        "successful": products_result.get("successful")
    }
    
    # Step 6: Update seasonal config
    print(f"\n📝 Step 6: Updating seasonal config...")
    
    new_config = {
        "season": season,
        "lastUpdated": datetime.now().strftime("%Y-%m-%d"),
        "hero": {
            "backgroundImage": f"images/hero/{safe_season}-hero.png",
            "badge": season,
            "headline": "Go Ahead",
            "subheadline": subheadline,
            "ctaText": "Shop Collection",
            "ctaLink": "#highlights",
            "featuredProducts": featured_products
        },
        "highlights": {
            "title": f"{season_key.title()} Essentials",
            "subtitle": f"Performance gear engineered for {season_key} training",
            "products": highlight_products,
            "maxProducts": 8,
            "badges": {
                featured_products[0]: "Seasonal Pick" if featured_products else None,
                featured_products[1]: f"{season_key.title()} Essential" if len(featured_products) > 1 else None,
            }
        },
        "theme": {
            "primaryColor": ZAVA_BRAND_COLORS["black"],
            "accentColor": accent_color,
            "mood": mood,
            "designNotes": f"Seasonal accent {accent_color} applied to hero and product images"
        }
    }
    
    config_path = update_seasonal_config(new_config)
    print(f"✅ Config updated: {config_path}")
    results["steps"]["config"] = config_path
    
    # Step 7: Update HTML to point to new hero image
    print(f"\n📝 Step 7: Updating HTML hero image reference...")
    html_path = STOREFRONT_DIR / "index.html"
    if html_path.exists():
        html_content = html_path.read_text()
        import re
        # Update the hero image src in HTML
        new_html = re.sub(
            r'src="images/hero/[^"]+\.png"',
            f'src="images/hero/{safe_season}-hero.png"',
            html_content
        )
        html_path.write_text(new_html)
        print(f"✅ HTML updated with new hero image path")
    
    # Step 8: Save this version automatically
    print(f"\n💾 Step 8: Saving version backup...")
    scripts_dir = STOREFRONT_DIR / "scripts"
    if scripts_dir.exists():
        sys.path.insert(0, str(scripts_dir))
        try:
            from save_version import save_version as save_ver
            version_result = save_ver(season, str(STOREFRONT_DIR))
            if version_result.get("success"):
                print(f"✅ Version saved: {version_result['version_path']}")
                print(f"   Files backed up: {version_result['files_saved']}")
                results["steps"]["version_backup"] = version_result["version_path"]
            else:
                print(f"⚠️ Version save warning: {version_result.get('error')}")
        except ImportError as e:
            print(f"⚠️ Could not import save_version script: {e}")
    else:
        print(f"⚠️ Scripts directory not found, skipping version backup")
    
    # Summary
    print(f"\n{'='*60}")
    print("SEASONAL UPDATE COMPLETE")
    print('='*60)
    print(f"Season: {season}")
    print(f"Accent Color: {accent_color}")
    print(f"Hero: {hero_path}")
    print(f"Products Updated: {products_result.get('successful')}/{products_result.get('total')}")
    print(f"Version Saved: {results['steps'].get('version_backup', 'N/A')}")
    print(f"Preview: http://localhost:3000")
    print('='*60)
    
    results["success"] = True
    return results


if __name__ == "__main__":
    if len(sys.argv) > 1:
        season_arg = " ".join(sys.argv[1:])
        result = run_seasonal_update(season_arg)
        print(f"\nResult: {json.dumps(result, indent=2)}")
    else:
        print("Zava Seasonal Changes Agent")
        print("="*50)
        print("\nUsage: python agent.py '<season>'")
        print("\nExamples:")
        print("  python agent.py 'Summer 2026'")
        print("  python agent.py 'Winter 2026'")
        print("  python agent.py 'Football Season'")
        print("  python agent.py 'Spring 2026'")
        print("\nThis will:")
        print("  1. Select seasonal accent color")
        print("  2. Generate hero banner with accent color")
        print("  3. Regenerate seasonal product images with matching accent")
        print("  4. Update seasonal-config.json")
