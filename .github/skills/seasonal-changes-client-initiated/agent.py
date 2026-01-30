#!/usr/bin/env python3
"""
Seasonal Changes - Client Initiated Skill

Handles seasonal theme switching triggered by customer search queries.
Switches between existing summer and winter versions without regenerating images.
"""

import json
import os
import shutil
import sys
from pathlib import Path

# Base paths
BASE_DIR = Path(__file__).parent.parent.parent.parent
STOREFRONT_DIR = BASE_DIR / "zava-storefront"
VERSIONS_DIR = STOREFRONT_DIR / "versions"

# Seasonal keywords for detection
SUMMER_KEYWORDS = [
    "summer", "warm weather", "hot", "beach", "running tank", "lightweight",
    "breathable", "cooling", "heat", "sun", "shorts", "tank top", "leggings",
    "tank", "tee", "performance", "running", "cycling shorts", "warm", "bright"
]

WINTER_KEYWORDS = [
    "winter", "cold", "insulated", "thermal", "snow", "ski", "gloves",
    "jacket", "hoodie", "base layer", "freezing", "ice", "frost", "cozy"
]

# Product catalog with keywords for matching
SUMMER_PRODUCTS = [
    {
        "name": "Pro Performance Tee",
        "category": "Tops",
        "price": 28.0,
        "keywords": ["tee", "shirt", "top", "performance", "running", "training"],
        "imagePath": "images/products/pro-performance-tee.png"
    },
    {
        "name": "Womens Running Tank",
        "category": "Tops", 
        "price": 32.0,
        "keywords": ["tank", "top", "women", "female", "running", "sleeveless"],
        "imagePath": "images/products/womens-running-tank.png"
    },
    {
        "name": "Womens Performance Leggings",
        "category": "Bottoms",
        "price": 68.0,
        "keywords": ["leggings", "tights", "women", "female", "running", "pants"],
        "imagePath": "images/products/womens-performance-leggings.png"
    },
    {
        "name": "Endurance Cycling Shorts",
        "category": "Bottoms",
        "price": 55.0,
        "keywords": ["shorts", "cycling", "bike", "bottoms"],
        "imagePath": "images/products/endurance-cycling-shorts.png"
    },
    {
        "name": "Lightweight Running Shoes",
        "category": "Footwear",
        "price": 125.0,
        "keywords": ["shoes", "running", "footwear", "sneakers", "trainers"],
        "imagePath": "images/products/lightweight-running-shoes.png"
    }
]

WINTER_PRODUCTS = [
    {
        "name": "Insulated Ski Jacket",
        "category": "Outerwear",
        "price": 180.0,
        "keywords": ["jacket", "ski", "insulated", "warm", "coat", "outerwear"],
        "imagePath": "images/products/insulated-ski-jacket.png"
    },
    {
        "name": "Thermal Cycling Jacket",
        "category": "Outerwear",
        "price": 110.0,
        "keywords": ["jacket", "cycling", "thermal", "bike", "outerwear"],
        "imagePath": "images/products/thermal-cycling-jacket.png"
    },
    {
        "name": "Corporate Training Hoodie",
        "category": "Tops",
        "price": 72.0,
        "keywords": ["hoodie", "sweatshirt", "training", "warm", "top"],
        "imagePath": "images/products/corporate-training-hoodie.png"
    },
    {
        "name": "All-Weather Base Layer",
        "category": "Tops",
        "price": 65.0,
        "keywords": ["base layer", "thermal", "underwear", "layer", "top"],
        "imagePath": "images/products/all-weather-base-layer.png"
    },
    {
        "name": "Snow Trail Gloves",
        "category": "Accessories",
        "price": 35.0,
        "keywords": ["gloves", "snow", "winter", "hands", "accessories"],
        "imagePath": "images/products/snow-trail-gloves.png"
    }
]


def detect_season(query: str) -> str:
    """Detect which season the search query is asking for."""
    query_lower = query.lower()
    
    summer_score = sum(1 for kw in SUMMER_KEYWORDS if kw in query_lower)
    winter_score = sum(1 for kw in WINTER_KEYWORDS if kw in query_lower)
    
    if summer_score > winter_score:
        return "summer"
    elif winter_score > summer_score:
        return "winter"
    else:
        # Default to summer if ambiguous (since demo goes winter -> summer)
        return "summer"


def find_best_matching_product(query: str, products: list) -> dict:
    """Find the product that best matches the search query."""
    query_lower = query.lower()
    
    best_match = None
    best_score = 0
    
    for product in products:
        score = 0
        # Check product name
        if product["name"].lower() in query_lower:
            score += 10
        # Check keywords
        for keyword in product["keywords"]:
            if keyword in query_lower:
                score += 2
        # Check category
        if product["category"].lower() in query_lower:
            score += 1
            
        if score > best_score:
            best_score = score
            best_match = product
    
    # If no match, return first product as default
    return best_match if best_match else products[0]


def switch_to_season(season: str, featured_product: dict):
    """Switch the storefront to the specified season's version."""
    
    if season == "summer":
        source_dir = VERSIONS_DIR / "summer-2026-demo"
        season_name = "Summer 2026"
        accent_color = "#FFD700"
    else:
        source_dir = VERSIONS_DIR / "winter-2026-demo"
        season_name = "Winter 2026"
        accent_color = "#9EC9D9"
    
    if not source_dir.exists():
        print(f"Error: Version directory not found: {source_dir}")
        return False
    
    print(f"\n🔄 Switching to {season_name} theme...")
    
    # Copy version files to main storefront
    # CSS
    shutil.copy(source_dir / "css" / "styles.css", STOREFRONT_DIR / "css" / "styles.css")
    print("  ✓ Updated styles.css")
    
    # JS
    shutil.copy(source_dir / "js" / "app.js", STOREFRONT_DIR / "js" / "app.js")
    print("  ✓ Updated app.js")
    
    # HTML
    shutil.copy(source_dir / "index.html", STOREFRONT_DIR / "index.html")
    print("  ✓ Updated index.html")
    
    # Data files
    shutil.copy(source_dir / "data" / "seasonal-config.json", STOREFRONT_DIR / "data" / "seasonal-config.json")
    shutil.copy(source_dir / "data" / "products.json", STOREFRONT_DIR / "data" / "products.json")
    print("  ✓ Updated data files")
    
    # Copy hero image
    hero_source = source_dir / "images" / "hero"
    hero_dest = STOREFRONT_DIR / "images" / "hero"
    for img in hero_source.glob("*.png"):
        shutil.copy(img, hero_dest / img.name)
    print("  ✓ Updated hero images")
    
    # Update seasonal config to highlight the searched product
    update_featured_product(featured_product, season)
    
    print(f"\n✅ Successfully switched to {season_name}")
    print(f"   Featured product: {featured_product['name']}")
    print(f"   Accent color: {accent_color}")
    
    return True


def update_featured_product(product: dict, season: str):
    """Update the seasonal config to feature the searched product."""
    config_path = STOREFRONT_DIR / "data" / "seasonal-config.json"
    
    with open(config_path, 'r') as f:
        config = json.load(f)
    
    # Add the searched product as the first featured product in hero
    featured = config["hero"]["featuredProducts"]
    if product["name"] not in featured:
        featured.insert(0, product["name"])
        featured = featured[:3]  # Keep only top 3
    else:
        # Move to first position
        featured.remove(product["name"])
        featured.insert(0, product["name"])
    config["hero"]["featuredProducts"] = featured
    
    # Add a badge for the searched product
    config["highlights"]["badges"][product["name"]] = "Best Match"
    
    with open(config_path, 'w') as f:
        json.dump(config, f, indent=2)
    
    print(f"  ✓ Featured '{product['name']}' as best match")


def run_client_initiated_change(search_query: str):
    """Main function to handle client-initiated seasonal change."""
    
    print("=" * 60)
    print("🔍 ZAVA Seasonal Storefront - Client Search Handler")
    print("=" * 60)
    print(f"\nCustomer search: \"{search_query}\"")
    
    # Step 1: Detect season from query
    detected_season = detect_season(search_query)
    print(f"\n📅 Detected season: {detected_season.upper()}")
    
    # Step 2: Find best matching product
    products = SUMMER_PRODUCTS if detected_season == "summer" else WINTER_PRODUCTS
    best_product = find_best_matching_product(search_query, products)
    print(f"🎯 Best matching product: {best_product['name']} (${best_product['price']})")
    
    # Step 3: Switch to the appropriate season
    success = switch_to_season(detected_season, best_product)
    
    if success:
        print("\n" + "=" * 60)
        print("✨ Storefront updated! Refresh browser to see changes.")
        print("=" * 60)
    
    return {
        "success": success,
        "season": detected_season,
        "featured_product": best_product["name"],
        "message": f"Switched to {detected_season} theme with {best_product['name']} featured"
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python agent.py \"<search query>\"")
        print("Example: python agent.py \"I need lightweight clothes for summer running\"")
        sys.exit(1)
    
    search_query = " ".join(sys.argv[1:])
    result = run_client_initiated_change(search_query)
    print(f"\nResult: {json.dumps(result, indent=2)}")
