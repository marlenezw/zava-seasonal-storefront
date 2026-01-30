#!/usr/bin/env python3
"""
Save Version Script for Zava Seasonal Storefront

Creates a backup of the current website version including:
- HTML, CSS, JS files
- Seasonal config and products data
- Hero and product images for the current season
- Trend reports

Usage:
    python save_version.py <season_name>
    python save_version.py "Summer 2026"
    python save_version.py winter-2026
"""

import json
import shutil
import sys
from datetime import datetime
from pathlib import Path


def normalize_version_name(season: str) -> str:
    """Convert season name to folder-safe format."""
    return season.lower().replace(" ", "-").replace("_", "-")


def save_version(season_name: str, storefront_path: str = None) -> dict:
    """
    Save the current storefront version to the versions folder.
    
    Args:
        season_name: Name of the season (e.g., "Summer 2026")
        storefront_path: Path to the storefront directory (defaults to parent of scripts/)
    
    Returns:
        dict with success status and details
    """
    # Determine paths
    if storefront_path:
        storefront = Path(storefront_path)
    else:
        storefront = Path(__file__).parent.parent
    
    version_name = normalize_version_name(season_name)
    versions_dir = storefront / "versions"
    version_dir = versions_dir / version_name
    
    # Create versions directory if needed
    versions_dir.mkdir(exist_ok=True)
    
    # Remove existing version if present
    if version_dir.exists():
        shutil.rmtree(version_dir)
    
    version_dir.mkdir()
    
    saved_files = []
    
    try:
        # 1. Save main files
        for file in ["index.html"]:
            src = storefront / file
            if src.exists():
                shutil.copy2(src, version_dir / file)
                saved_files.append(file)
        
        # 2. Save CSS
        css_src = storefront / "css" / "styles.css"
        if css_src.exists():
            shutil.copy2(css_src, version_dir / "styles.css")
            saved_files.append("styles.css")
        
        # 3. Save JS
        js_src = storefront / "js" / "app.js"
        if js_src.exists():
            shutil.copy2(js_src, version_dir / "app.js")
            saved_files.append("app.js")
        
        # 4. Save data files
        data_dir = version_dir / "data"
        data_dir.mkdir(exist_ok=True)
        
        for data_file in ["seasonal-config.json", "products.json"]:
            src = storefront / "data" / data_file
            if src.exists():
                shutil.copy2(src, data_dir / data_file)
                saved_files.append(f"data/{data_file}")
        
        # 5. Save trend report if exists
        trend_reports = storefront / "data" / "trend-reports"
        if trend_reports.exists():
            for trend_file in trend_reports.glob(f"*{version_name}*.md"):
                shutil.copy2(trend_file, data_dir / trend_file.name)
                saved_files.append(f"data/{trend_file.name}")
        
        # 6. Save hero image
        hero_dir = version_dir / "hero"
        hero_dir.mkdir(exist_ok=True)
        
        hero_images = storefront / "images" / "hero"
        if hero_images.exists():
            for hero_file in hero_images.glob(f"*{version_name}*"):
                shutil.copy2(hero_file, hero_dir / hero_file.name)
                saved_files.append(f"hero/{hero_file.name}")
        
        # 7. Save product images (copy all current ones)
        products_dir = version_dir / "products"
        products_dir.mkdir(exist_ok=True)
        
        product_images = storefront / "images" / "products"
        if product_images.exists():
            for img_file in product_images.glob("*.png"):
                shutil.copy2(img_file, products_dir / img_file.name)
                saved_files.append(f"products/{img_file.name}")
        
        # 8. Create version metadata
        metadata = {
            "season": season_name,
            "version_name": version_name,
            "saved_at": datetime.now().isoformat(),
            "files": saved_files
        }
        
        with open(version_dir / "version-info.json", "w") as f:
            json.dump(metadata, f, indent=2)
        
        return {
            "success": True,
            "version_name": version_name,
            "version_path": str(version_dir),
            "files_saved": len(saved_files),
            "message": f"Version '{season_name}' saved to {version_dir}"
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "message": f"Failed to save version: {e}"
        }


def list_versions(storefront_path: str = None) -> list:
    """List all saved versions."""
    if storefront_path:
        storefront = Path(storefront_path)
    else:
        storefront = Path(__file__).parent.parent
    
    versions_dir = storefront / "versions"
    
    if not versions_dir.exists():
        return []
    
    versions = []
    for version_dir in versions_dir.iterdir():
        if version_dir.is_dir():
            info_file = version_dir / "version-info.json"
            if info_file.exists():
                with open(info_file) as f:
                    info = json.load(f)
                    versions.append(info)
            else:
                versions.append({
                    "version_name": version_dir.name,
                    "saved_at": "unknown"
                })
    
    return sorted(versions, key=lambda x: x.get("saved_at", ""), reverse=True)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python save_version.py <season_name>")
        print("Example: python save_version.py 'Summer 2026'")
        sys.exit(1)
    
    season = sys.argv[1]
    result = save_version(season)
    
    if result["success"]:
        print(f"✅ {result['message']}")
        print(f"   Files saved: {result['files_saved']}")
    else:
        print(f"❌ {result['message']}")
        sys.exit(1)
