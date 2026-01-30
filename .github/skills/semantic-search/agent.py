"""
Semantic Search Skill for Zava Storefront

Uses Azure OpenAI embeddings to enable natural language product search.
"""

import json
import os
import sys
from pathlib import Path
from typing import Optional

# Azure OpenAI
from openai import AzureOpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider

# Paths
SKILL_DIR = Path(__file__).parent
PROJECT_ROOT = SKILL_DIR.parent.parent.parent
PRODUCTS_PATH = PROJECT_ROOT / "zava-storefront" / "data" / "products.json"
EMBEDDINGS_PATH = SKILL_DIR / "embeddings.json"

# Azure OpenAI config
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT", "https://marlenefoundryeastus2.cognitiveservices.azure.com/")
EMBEDDING_MODEL = "text-embedding-ada-002"


def get_openai_client() -> AzureOpenAI:
    """Create Azure OpenAI client with managed identity."""
    credential = DefaultAzureCredential()
    token_provider = get_bearer_token_provider(credential, "https://cognitiveservices.azure.com/.default")
    
    return AzureOpenAI(
        api_version="2024-02-15-preview",
        azure_endpoint=AZURE_OPENAI_ENDPOINT,
        azure_ad_token_provider=token_provider
    )


def get_embedding(client: AzureOpenAI, text: str) -> list[float]:
    """Generate embedding for a text string."""
    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=text
    )
    return response.data[0].embedding


def product_to_text(product: dict) -> str:
    """Convert product to searchable text representation."""
    parts = [
        product.get("name", ""),
        product.get("category", ""),
        f"${product.get('unitPrice', 0):.0f}",
    ]
    return " ".join(parts)


def cosine_similarity(a: list[float], b: list[float]) -> float:
    """Calculate cosine similarity between two vectors."""
    dot_product = sum(x * y for x, y in zip(a, b))
    norm_a = sum(x * x for x in a) ** 0.5
    norm_b = sum(x * x for x in b) ** 0.5
    
    if norm_a == 0 or norm_b == 0:
        return 0.0
    
    return dot_product / (norm_a * norm_b)


def load_products() -> list[dict]:
    """Load products from JSON file."""
    with open(PRODUCTS_PATH, "r") as f:
        return json.load(f)


def load_embeddings() -> dict:
    """Load pre-computed embeddings."""
    if not EMBEDDINGS_PATH.exists():
        return {"products": []}
    
    with open(EMBEDDINGS_PATH, "r") as f:
        return json.load(f)


def save_embeddings(data: dict):
    """Save embeddings to JSON file."""
    with open(EMBEDDINGS_PATH, "w") as f:
        json.dump(data, f, indent=2)


def reindex_products():
    """Generate embeddings for all products."""
    print("🔄 Reindexing products...")
    
    client = get_openai_client()
    products = load_products()
    
    embeddings_data = {"products": []}
    
    for i, product in enumerate(products):
        text = product_to_text(product)
        print(f"  [{i+1}/{len(products)}] Embedding: {product['name']}")
        
        embedding = get_embedding(client, text)
        
        embeddings_data["products"].append({
            "name": product["name"],
            "category": product["category"],
            "unitPrice": product["unitPrice"],
            "imagePath": product.get("imagePath", ""),
            "text": text,
            "embedding": embedding
        })
    
    save_embeddings(embeddings_data)
    print(f"✅ Indexed {len(products)} products to {EMBEDDINGS_PATH}")
    
    return embeddings_data


def search(query: str, top_k: int = 5) -> list[dict]:
    """
    Search products using semantic similarity.
    
    Args:
        query: Natural language search query
        top_k: Number of results to return
        
    Returns:
        List of products with similarity scores
    """
    # Load embeddings
    embeddings_data = load_embeddings()
    
    if not embeddings_data.get("products"):
        print("⚠️ No embeddings found. Run with --reindex first.")
        return []
    
    # Generate query embedding
    client = get_openai_client()
    query_embedding = get_embedding(client, query)
    
    # Calculate similarities
    results = []
    for product in embeddings_data["products"]:
        score = cosine_similarity(query_embedding, product["embedding"])
        results.append({
            "name": product["name"],
            "category": product["category"],
            "unitPrice": product["unitPrice"],
            "imagePath": product["imagePath"],
            "score": round(score, 4)
        })
    
    # Sort by score descending
    results.sort(key=lambda x: x["score"], reverse=True)
    
    return results[:top_k]


def main():
    """CLI entry point."""
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python agent.py 'search query'    - Search products")
        print("  python agent.py --reindex         - Regenerate embeddings")
        sys.exit(1)
    
    arg = sys.argv[1]
    
    if arg == "--reindex":
        reindex_products()
    else:
        query = " ".join(sys.argv[1:])
        print(f"🔍 Searching: '{query}'")
        print()
        
        results = search(query)
        
        if not results:
            print("No results found.")
            return
        
        print("Results:")
        print("-" * 50)
        for i, result in enumerate(results, 1):
            print(f"{i}. {result['name']}")
            print(f"   Category: {result['category']}")
            print(f"   Price: ${result['unitPrice']:.2f}")
            print(f"   Relevance: {result['score']:.2%}")
            print()
        
        # Output JSON for programmatic use
        print("\nJSON Output:")
        print(json.dumps({"query": query, "results": results}, indent=2))


if __name__ == "__main__":
    main()
