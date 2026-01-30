"""
Image Generation Tool using Azure OpenAI Responses API

This module provides image generation capability using Azure OpenAI's
built-in image_generation tool via the Responses API.

Supports:
- General image generation
- Hero banner generation (1920x800 landscape)
- Product image generation (800x800 square)
"""
import base64
import os
from pathlib import Path

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

# Load environment variables
load_dotenv()

# Configuration
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4.1-mini")

# Zava Brand Colors for image generation
ZAVA_COLORS = {
    "black": "#0A0C0C",
    "white": "#FFFFFF",
    "light_blue": "#9EC9D9",
    "slate": "#183D4C",
}


def generate_image(prompt: str, output_path: str = None) -> dict:
    """
    Generate an image using Azure OpenAI's image generation tool.
    
    Args:
        prompt: Description of the image to generate
        output_path: Optional path to save the image
    
    Returns:
        dict with 'success', 'image_path', and 'message'
    """
    try:
        # Create a token provider for Entra ID authentication (keyless)
        token_provider = get_bearer_token_provider(
            DefaultAzureCredential(),
            "https://cognitiveservices.azure.com/.default",
        )

        # Create the model with Responses API enabled
        model = ChatOpenAI(
            model=AZURE_OPENAI_DEPLOYMENT,
            base_url=AZURE_OPENAI_ENDPOINT,
            api_key=token_provider,
            temperature=0.7,
            use_responses_api=True,
            default_headers={"x-ms-oai-image-generation-deployment":"gpt-image-1", "api_version":"preview"}
        )

        # Create agent with image generation tool
        agent = create_agent(
            model=model,
            tools=[{"type": "image_generation"}],
            system_prompt="You are an image generation assistant. Generate the requested image.",
        )

        # Generate the image
        messages = [{"role": "user", "content": prompt}]
        response = agent.invoke({"messages": messages})
        
        # Extract base64 image data from response
        image_data = None
        if 'messages' in response:
            for msg in response['messages']:
                if hasattr(msg, 'content') and isinstance(msg.content, list):
                    for item in msg.content:
                        if isinstance(item, dict) and 'result' in item:
                            image_data = item['result']
                            break
        
        if not image_data:
            return {
                "success": False,
                "error": "No image data in response",
                "message": "Image generation completed but no image data found"
            }
        
        # If output_path provided, save the image
        if output_path:
            output_file = Path(output_path)
            output_file.parent.mkdir(parents=True, exist_ok=True)
            
            # Decode base64 and save
            image_bytes = base64.b64decode(image_data)
            with open(output_file, 'wb') as f:
                f.write(image_bytes)
            
            return {
                "success": True,
                "image_path": str(output_file),
                "message": f"Image generated and saved to {output_path}"
            }
        
        return {
            "success": True,
            "image_data": image_data[:100] + "...",
            "message": "Image generated successfully"
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "message": f"Image generation failed: {str(e)}"
        }


def generate_hero_image(
    season: str,
    theme: str,
    featured_products: list[str],
    mood: str = "athletic",
    seasonal_accent_color: str = None,
    output_path: str = None
) -> dict:
    """
    Generate a hero banner image for the Zava Seasonal Storefront.
    
    Args:
        season: Season name (e.g., "Winter 2026")
        theme: Theme keywords (e.g., "cozy, warm, performance")
        featured_products: List of product names to feature
        mood: Overall mood (athletic, cozy, energetic, fresh, competitive)
        seasonal_accent_color: Optional seasonal accent color (hex) to complement brand colors
        output_path: Path to save the image (optional)
    
    Returns:
        dict with 'success', 'image_path', and 'message'
    """
    # Build the prompt using Zava brand guidelines
    products_text = ", ".join(featured_products)
    
    # Use seasonal accent if provided, otherwise use brand light blue
    accent_color = seasonal_accent_color if seasonal_accent_color else ZAVA_COLORS['light_blue']
    
    # Base hero image style description - consistent across all seasons
    BASE_HERO_STYLE = """
BASE DESIGN (ALWAYS USE THIS AS INSPIRATION):
- Abstract athletic/tech composition - NO HUMANS, NO PEOPLE, NO ATHLETES
- Flowing fabric textures and smart fiber mesh patterns
- Dynamic motion lines suggesting speed and performance  
- Subtle data visualization elements (thin glowing lines, circuit-like patterns, particle effects)
- Athletic equipment silhouettes or abstract shapes (optional)
- Dramatic lighting with depth and dimension
- Premium, high-end product photography aesthetic without actual products
"""
    
    prompt = f"""Create a professional e-commerce hero banner for Zava smart athletic wear.

BRAND IDENTITY:
- Zava is a premium smart fiber athletic brand
- Tagline: "Go Ahead" - confidence, innovation, performance
- Tech-forward, modern, professional

{BASE_HERO_STYLE}

SEASONAL VARIATION:
- Season: {season}
- Theme: {theme}
- Mood: {mood}
- Seasonal accent color: {accent_color} (use this for glows, highlights, rim lighting to evoke the season)

COLOR PALETTE (MUST USE):
- Primary background: Deep black ({ZAVA_COLORS['black']}) or dark slate ({ZAVA_COLORS['slate']})
- Seasonal accent color: {accent_color} (for highlights, glows, atmospheric lighting)
- Secondary accent: Light blue ({ZAVA_COLORS['light_blue']}) for tech/data elements
- Keep left 40% darker for white text overlay

CRITICAL REQUIREMENTS:
- ABSOLUTELY NO HUMANS, PEOPLE, FACES, OR ATHLETES IN THE IMAGE
- ABSOLUTELY NO TEXT, WORDS, LETTERS, LOGOS, OR TYPOGRAPHY OF ANY KIND
- Focus on abstract patterns, fabric textures, tech elements, and atmospheric design
- The seasonal accent color ({accent_color}) should be PROMINENTLY VISIBLE as the main visual differentiator
- Make the accent color bold and vibrant - it should be immediately obvious what season this represents
- Clean composition with clear focal point on the right side
- Left 30% can be darker for text overlay

DIMENSIONS: 1920x800 pixels (landscape banner format)

DO NOT include:
- Any text, words, letters, or typography
- Any humans, people, faces, athletes, or body parts
- Logos or brand marks
- Price tags or promotional elements"""

    # Generate default output path if not provided
    if not output_path:
        safe_season = season.lower().replace(" ", "-")
        output_path = f"zava-storefront/images/hero/{safe_season}-hero.png"
    
    return generate_image(prompt, output_path)


def generate_product_image(
    product_name: str,
    category: str,
    seasonal_accent_color: str = None,
    output_path: str = None
) -> dict:
    """
    Generate a product image for the Zava Seasonal Storefront.
    
    Args:
        product_name: Name of the product
        category: Product category (Tops, Bottoms, Outerwear, Footwear, Accessories)
        seasonal_accent_color: Optional accent color for seasonal variation
        output_path: Path to save the image (optional)
    
    Returns:
        dict with 'success', 'image_path', and 'message'
    """
    # Use seasonal accent if provided, otherwise use brand light blue
    accent_color = seasonal_accent_color if seasonal_accent_color else ZAVA_COLORS['light_blue']
    
    # Category-specific descriptions
    category_details = {
        "Tops": "athletic performance shirt or jersey, moisture-wicking fabric texture visible",
        "Bottoms": "athletic shorts or training pants, technical fabric with stretch panels",
        "Outerwear": "athletic jacket or hoodie, weather-resistant technical material",
        "Footwear": "athletic running or training shoe, modern design with visible tech features",
        "Accessories": "athletic accessory (gloves, backpack, or gear bag), functional design"
    }
    
    product_desc = category_details.get(category, "athletic performance wear")
    
    prompt = f"""Create a professional product photograph for Zava smart athletic wear.

PRODUCT: {product_name}
TYPE: {product_desc}

STYLE REQUIREMENTS:
- Clean, minimalist product photography on dark background
- Background color: Deep black ({ZAVA_COLORS['black']}) or dark slate ({ZAVA_COLORS['slate']})
- Product should have subtle accent highlights in {accent_color}
- Premium, tech-forward aesthetic
- Smart fiber/data visualization subtle elements on the product
- Professional lighting with dramatic shadows
- Product centered in frame

COLOR PALETTE:
- Background: {ZAVA_COLORS['black']} or {ZAVA_COLORS['slate']}
- Product accents: {accent_color}
- Secondary highlights: {ZAVA_COLORS['light_blue']}

CRITICAL:
- NO humans or body parts
- NO text or logos on the product
- NO mannequins
- Product only, floating or on subtle surface
- High-end e-commerce photography style

DIMENSIONS: 800x800 pixels (square product image)"""

    # Generate default output path if not provided
    if not output_path:
        safe_name = product_name.lower().replace(" ", "-")
        output_path = f"zava-storefront/images/products/{safe_name}.png"
    
    return generate_image(prompt, output_path)


def generate_seasonal_product_images(
    product_names: list[str],
    seasonal_accent_color: str,
    products_json_path: str = "zava-storefront/data/products.json",
    skip_existing: bool = True
) -> dict:
    """
    Generate product images for seasonal products with matching accent color.
    
    Args:
        product_names: List of product names to generate images for
        seasonal_accent_color: Accent color for the season
        products_json_path: Path to products.json to look up categories
        skip_existing: If True, skip products that already have images (default: True)
    
    Returns:
        dict with results for each product
    """
    import json
    
    # Load products to get categories
    products = []
    if Path(products_json_path).exists():
        with open(products_json_path) as f:
            products = json.load(f)
    
    # Create lookup by name
    product_lookup = {p['name']: p for p in products}
    
    results = {
        "total": len(product_names),
        "successful": 0,
        "failed": 0,
        "skipped": 0,
        "products": {}
    }
    
    for product_name in product_names:
        # Check if image already exists
        safe_name = product_name.lower().replace(" ", "-")
        output_path = f"zava-storefront/images/products/{safe_name}.png"
        
        if skip_existing and Path(output_path).exists():
            print(f"⏭️  Skipping {product_name} - image already exists")
            results['skipped'] += 1
            results['products'][product_name] = {
                "success": True,
                "skipped": True,
                "image_path": output_path,
                "message": "Image already exists"
            }
            continue
        
        print(f"\n{'='*50}")
        print(f"Generating seasonal image: {product_name}")
        
        # Get category from products.json
        product_info = product_lookup.get(product_name, {})
        category = product_info.get('category', 'Tops')
        
        print(f"Category: {category}")
        print(f"Accent color: {seasonal_accent_color}")
        print('='*50)
        
        result = generate_product_image(
            product_name=product_name,
            category=category,
            seasonal_accent_color=seasonal_accent_color
        )
        
        if result.get('success'):
            results['successful'] += 1
            print(f"✅ Saved: {result.get('image_path')}")
        else:
            results['failed'] += 1
            print(f"❌ Failed: {result.get('error')}")
        
        results['products'][product_name] = result
    
    print(f"\n{'='*50}")
    print(f"COMPLETE: {results['successful']} generated, {results['skipped']} skipped, {results['failed']} failed (of {results['total']} total)")
    print('='*50)
    
    return results


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Image Generation Tool for Zava Seasonal Storefront")
        print("="*50)
        print("\nUsage:")
        print("  python image_gen.py hero '<season>' '<theme>' '<mood>'")
        print("  python image_gen.py product '<name>' '<category>'")
        print("\nExamples:")
        print("  python image_gen.py hero 'Winter 2026' 'cozy, snow, performance' 'cozy'")
        print("  python image_gen.py product 'Pro Performance Tee' 'Tops'")
        sys.exit(0)
    
    command = sys.argv[1]
    
    if command == "hero":
        season = sys.argv[2] if len(sys.argv) > 2 else "Winter 2026"
        theme = sys.argv[3] if len(sys.argv) > 3 else "athletic, performance"
        mood = sys.argv[4] if len(sys.argv) > 4 else "athletic"
        
        print(f"Generating hero image for {season}...")
        result = generate_hero_image(season, theme, [], mood)
        print(result)
        
    elif command == "product":
        name = sys.argv[2] if len(sys.argv) > 2 else "Pro Performance Tee"
        category = sys.argv[3] if len(sys.argv) > 3 else "Tops"
        
        print(f"Generating product image for {name}...")
        result = generate_product_image(name, category)
        print(result)
    
    else:
        print(f"Unknown command: {command}")
        print("Use 'hero' or 'product'")
