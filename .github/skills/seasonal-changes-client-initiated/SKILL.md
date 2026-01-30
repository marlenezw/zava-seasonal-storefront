# Seasonal Changes - Client Initiated Skill

This skill handles seasonal theme switching triggered by customer search queries on the Zava storefront.

## Purpose

When a customer searches for products related to a different season (e.g., searching for "summer clothes" on the winter storefront), this skill:

1. Detects the seasonal intent from the search query
2. Switches the website to the appropriate seasonal theme
3. Highlights the product most relevant to the customer's search query

## Trigger

This skill is triggered when:
- A customer uses the search bar on the storefront
- The search query indicates interest in a different season's products

## Keywords to Detect

**Summer keywords**: summer, warm weather, hot, beach, running tank, lightweight, breathable, cooling, heat, sun, shorts, tank top, leggings

**Winter keywords**: winter, cold, warm, insulated, thermal, snow, ski, gloves, jacket, hoodie, base layer

## Workflow

1. Parse the customer search query
2. Determine if it indicates a seasonal change (summer vs winter)
3. Find the most relevant product based on the search terms
4. Switch the website version:
   - For summer queries: Use `versions/summer-2026-demo/`
   - For winter queries: Use `versions/winter-2026-demo/`
5. Update the highlights section to feature the searched product first

## Usage

```bash
cd /Users/marlenemhangami/Downloads/zava_copilot
source zava_copilot/bin/activate
python .github/skills/seasonal-changes-client-initiated/agent.py "customer search query here"
```

## Example

```bash
python .github/skills/seasonal-changes-client-initiated/agent.py "I need lightweight clothes for summer running"
```

This would:
- Switch to summer-2026-demo theme
- Feature "Womens Running Tank" or "Pro Performance Tee" as the top product

## Available Products

### Summer Collection
- Pro Performance Tee ($28) - Tops
- Womens Running Tank ($32) - Tops
- Womens Performance Leggings ($68) - Bottoms
- Endurance Cycling Shorts ($55) - Bottoms
- Lightweight Running Shoes ($125) - Footwear

### Winter Collection
- Insulated Ski Jacket ($180) - Outerwear
- Thermal Cycling Jacket ($110) - Outerwear
- Corporate Training Hoodie ($72) - Tops
- All-Weather Base Layer ($65) - Tops
- Snow Trail Gloves ($35) - Accessories

## Important Notes

- This skill does NOT regenerate images - it uses existing seasonal versions
- This skill does NOT modify the agent code
- Simply copies the appropriate version files to the main storefront directory
