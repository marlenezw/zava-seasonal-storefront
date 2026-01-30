"""
Zava Product Image Generator

Generates professional product images for the Zava Seasonal Storefront
using Azure OpenAI's DALL-E image generation.

Based on the Zava Corporate Presentation visual style.
"""
import base64
import json
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
import requests

# Load environment variables from multiple locations
load_dotenv()
load_dotenv(Path(__file__).parent / ".env")

# Also try the brand-one-pager .env which has the Azure config
brand_one_pager_env = Path(__file__).parent.parent / "brand-one-pager" / ".env"
if brand_one_pager_env.exists():
    load_dotenv(brand_one_pager_env)

# Also try root .env
root_env = Path(__file__).parent.parent.parent.parent / ".env"
if root_env.exists():
    load_dotenv(root_env)

# Configuration
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_DALLE_DEPLOYMENT = os.getenv("AZURE_OPENAI_DALLE_DEPLOYMENT", "dall-e-3")

# Zava Brand Colors
ZAVA_BLACK = "#0A0C0C"
ZAVA_SLATE = "#183D4C"
ZAVA_LIGHT_BLUE = "#9EC9D9"
ZAVA_WHITE = "#FFFFFF"

# Output directory
PROJECT_ROOT = Path(__file__).parent.parent.parent.parent
PRODUCTS_IMAGE_DIR = PROJECT_ROOT / "zava-storefront" / "images" / "products"
PRODUCTS_IMAGE_DIR.mkdir(parents=True, exist_ok=True)

# Product-specific styling hints
PRODUCT_STYLES = {
    "Insulated Ski Jacket": {
        "description": "premium insulated ski jacket with high collar and multiple pockets",
        "context": "winter sports, snow, warmth",
        "features": "quilted insulation visible, weather-resistant outer shell, hood"
    },
    "Thermal Cycling Jacket": {
        "description": "sleek thermal cycling jacket with aerodynamic fit",
        "context": "cycling, cold weather riding, performance",
        "features": "form-fitting cut, reflective accents, breathable panels"
    },
    "Lightweight Running Shoes": {
        "description": "lightweight performance running shoes with responsive cushioning",
        "context": "running, marathon, speed",
        "features": "mesh upper, cushioned sole, dynamic design"
    },
    "Pro Performance Tee": {
        "description": "athletic performance t-shirt with moisture-wicking fabric",
        "context": "training, gym, sports",
        "features": "breathable mesh, athletic cut, technical fabric texture"
    },
    "Corporate Training Hoodie": {
        "description": "premium athletic hoodie with modern design",
        "context": "training, casual athletic, warm-up",
        "features": "soft interior, kangaroo pocket, adjustable hood"
    },
    "Endurance Cycling Shorts": {
        "description": "high-performance cycling shorts with compression fit",
        "context": "cycling, endurance, comfort",
        "features": "padded chamois, compression fabric, flatlock seams"
    },
    "All-Weather Base Layer": {
        "description": "technical base layer for temperature regulation",
        "context": "layering, all conditions, moisture management",
        "features": "seamless construction, body-mapped ventilation"
    },
    "Team Sports Backpack": {
        "description": "spacious athletic backpack with multiple compartments",
        "context": "sports, gym, travel",
        "features": "laptop sleeve, shoe compartment, water bottle pockets"
    },
    "Snow Trail Gloves": {
        "description": "insulated winter gloves with grip technology",
        "context": "winter sports, snow, cold protection",
        "features": "touchscreen compatible, waterproof, textured grip"
    }
}


def build_product_prompt(product_name: str, category: str) -> str:
    """Build a detailed prompt for product image generation."""
    
    style_info = PRODUCT_STYLES.get(product_name, {
        "description": f"premium athletic {product_name.lower()}",
        "context": "sports, performance, athletic",
        "features": "high-quality materials, modern design"
    })
    
    prompt = f"""Professional e-commerce product photography of a {style_info['description']}.

PRODUCT: {product_name}
CATEGORY: {category}

PHOTOGRAPHY STYLE:
- High-end sports apparel brand photography (Nike, Under Armour, Lululemon quality)
- Clean, professional studio shot
- Product is the hero - centered and well-lit
- Premium, aspirational feel

BACKGROUND:
- Dark moody gradient from deep black ({ZAVA_BLACK}) to slate blue ({ZAVA_SLATE})
- Subtle atmospheric depth, not flat
- Professional studio backdrop feel

LIGHTING:
- Professional three-point studio lighting
- Subtle cyan/blue rim light ({ZAVA_LIGHT_BLUE}) creating a tech-forward glow
- Soft shadows adding dimension
- Highlights showing fabric texture and material quality

PRODUCT DETAILS:
- Context: {style_info['context']}
- Key features to show: {style_info['features']}
- Smart fiber technology visible as subtle glowing thread patterns or mesh accents
- Premium construction and materials evident

TECHNICAL:
- 4K quality product photography
- Sharp focus on product
- Clean composition
- Square format (800x800)

DO NOT INCLUDE:
- Text, logos, or watermarks
- Human models or body parts
- Price tags or labels
- Cluttered backgrounds
- Cartoon or illustrated style

Generate a photorealistic, professional product image that would appear on a premium athletic brand's e-commerce website."""

    return prompt


def generate_product_image(product_name: str, category: str = "Athletic Wear") -> dict:
    """
    Generate a product image using Azure OpenAI DALL-E.
    
    Args:
        product_name: Name of the product
        category: Product category
    
    Returns:
        dict with success status and image path
    """
    try:
        # Check for required environment variables
        if not AZURE_OPENAI_ENDPOINT:
            return {
                "success": False,
                "error": "AZURE_OPENAI_ENDPOINT not set",
                "message": "Please set AZURE_OPENAI_ENDPOINT in your .env file"
            }
        
        # Build the prompt
        prompt = build_product_prompt(product_name, category)
        
        print(f"Generating image for: {product_name}")
        
        # Try using OpenAI client with Azure AD auth
        try:
            from openai import AzureOpenAI
            from azure.identity import DefaultAzureCredential, get_bearer_token_provider
            
            # Use Azure AD authentication (keyless)
            token_provider = get_bearer_token_provider(
                DefaultAzureCredential(),
                "https://cognitiveservices.azure.com/.default"
            )
            
            # Clean up endpoint URL
            endpoint = AZURE_OPENAI_ENDPOINT.rstrip('/').replace('/openai/v1', '')
            
            client = AzureOpenAI(
                api_version="2024-02-01",
                azure_endpoint=endpoint,
                azure_ad_token_provider=token_provider,
            )
            
            print(f"Using endpoint: {endpoint}")
            print(f"Using deployment: {AZURE_OPENAI_DALLE_DEPLOYMENT}")
            
            result = client.images.generate(
                model=AZURE_OPENAI_DALLE_DEPLOYMENT,
                prompt=prompt,
                n=1,
                size="1024x1024",
                response_format="b64_json"
            )
            
            image_data = result.data[0].b64_json
            
        except ImportError as e:
            return {
                "success": False,
                "error": f"Missing dependency: {e}",
                "message": "Please install: pip install openai azure-identity"
            }
        
        if not image_data:
            return {
                "success": False,
                "error": "No image data in response",
                "message": "Image generation completed but no image data found"
            }
        
        # Save the image
        safe_name = product_name.lower().replace(" ", "-")
        output_path = PRODUCTS_IMAGE_DIR / f"{safe_name}.png"
        
        image_bytes = base64.b64decode(image_data)
        with open(output_path, 'wb') as f:
            f.write(image_bytes)
        
        print(f"✅ Saved: {output_path}")
        
        return {
            "success": True,
            "image_path": str(output_path),
            "message": f"Image generated and saved to {output_path}"
        }
        
    except Exception as e:
        import traceback
        return {
            "success": False,
            "error": str(e),
            "traceback": traceback.format_exc(),
            "message": f"Image generation failed: {str(e)}"
        }


def generate_all_product_images() -> dict:
    """Generate images for all products in the catalog."""
    
    products_json = PROJECT_ROOT / "zava-storefront" / "data" / "products.json"
    
    if not products_json.exists():
        return {"success": False, "error": "products.json not found"}
    
    with open(products_json, 'r') as f:
        products = json.load(f)
    
    results = {}
    for product in products:
        name = product.get('name')
        category = product.get('category')
        
        if not name:
            continue
        
        print(f"\n{'='*50}")
        print(f"Generating: {name} ({category})")
        print('='*50)
        
        result = generate_product_image(name, category)
        results[name] = result
        
        if result.get('success'):
            # Update the image path in products.json to use .png
            product['imagePath'] = f"images/products/{name.lower().replace(' ', '-')}.png"
    
    # Save updated products.json with new image paths
    with open(products_json, 'w') as f:
        json.dump(products, f, indent=2)
    
    successful = sum(1 for r in results.values() if r.get('success'))
    print(f"\n{'='*50}")
    print(f"COMPLETE: {successful}/{len(results)} images generated")
    print('='*50)
    
    return {
        "success": True,
        "total": len(results),
        "successful": successful,
        "results": results
    }


if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "--all":
            result = generate_all_product_images()
        else:
            product_name = sys.argv[1]
            category = sys.argv[2] if len(sys.argv) > 2 else "Athletic Wear"
            result = generate_product_image(product_name, category)
        
        print(f"\nResult: {json.dumps(result, indent=2)}")
    else:
        print("Zava Product Image Generator")
        print("=" * 50)
        print("\nUsage:")
        print("  python agent.py '<product name>' [category]")
        print("  python agent.py --all")
        print("\nExamples:")
        print("  python agent.py 'Pro Performance Tee' 'Tops'")
        print("  python agent.py 'Insulated Ski Jacket' 'Outerwear'")
        print("  python agent.py --all")
        print("\nAvailable products:")
        for name in PRODUCT_STYLES.keys():
            print(f"  - {name}")
