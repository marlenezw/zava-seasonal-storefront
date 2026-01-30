# Zava Seasonal Storefront

A dynamic e-commerce storefront for **Zava**, a premium smart fiber athletic wear brand. The storefront automatically updates based on seasonal themes using AI-generated hero banners and product images.

## 🎯 Features

- **Seasonal Updates** - Automatically switch between Winter, Spring, Summer, Fall themes
- **AI-Generated Images** - Hero banners and product images generated with Azure OpenAI
- **Brand Consistent** - All updates follow Zava brand guidelines
- **Version Backups** - Each seasonal update is automatically saved

## 🚀 Quick Start

### Preview the Storefront

```bash
cd zava-storefront
python -m http.server 3000
```

Open http://localhost:3000

### Run a Seasonal Update

```bash
source zava_copilot/bin/activate
python .github/skills/seasonal-changes/agent.py "Winter 2026"
```

## 📁 Project Structure

```
├── .github/
│   ├── skills/
│   │   ├── seasonal-changes/      # Main seasonal update skill
│   │   │   ├── agent.py           # Seasonal update automation
│   │   │   ├── image_gen.py       # Image generation tools
│   │   │   └── SKILL.md           # Skill documentation
│   │   └── product-image-generator/
│   │       ├── agent.py           # Product image generation
│   │       └── image_gen.py       # Image generation tools
│   └── zava-brand-guide.md        # Brand guidelines
│
├── zava-storefront/
│   ├── index.html                 # Main storefront page
│   ├── css/styles.css             # Brand styling
│   ├── js/app.js                  # Dynamic content loading
│   ├── data/
│   │   ├── products.json          # Product catalog
│   │   └── seasonal-config.json   # Current season settings
│   └── images/
│       ├── hero/                  # Hero banner images
│       └── products/              # Product images
│
└── requirements.txt               # Python dependencies
```

## 🎨 Seasonal Themes

| Season | Accent Color | Products |
|--------|--------------|----------|
| Winter | Icy Blue `#A8D5E5` | Ski Jacket, Thermal Jacket, Gloves, Hoodie |
| Spring | Fresh Green `#7ED957` | Running Shoes, Tee, Shorts |
| Summer | Warm Orange `#FFB347` | Tee, Shorts, Running Shoes |
| Fall | Warm Tan `#D4A574` | Hoodie, Thermal Jacket, Backpack |

## 🛠️ How It Works

1. **Marketing requests a seasonal update** (e.g., "Switch to Winter 2026")
2. **Agent selects seasonal accent color** from predefined palette
3. **Agent picks appropriate products** for the season
4. **AI generates hero banner** - abstract tech design with seasonal colors (no humans/text)
5. **AI regenerates product images** - with matching accent color (skips existing)
6. **Config is updated** - seasonal-config.json with new settings
7. **Version is saved** - backup to versions/ folder

## 🏷️ Brand Guidelines

- **Tagline**: "Go Ahead"
- **Colors**: Black `#0A0C0C`, Slate `#183D4C`, Light Blue `#9EC9D9`
- **Style**: Premium, tech-forward, athletic
- **Hero images**: Abstract designs only - NO humans, NO text

## 📋 Requirements

- Python 3.10+
- Azure OpenAI access (for image generation)
- Dependencies: `pip install -r requirements.txt`

## 📄 License

Proprietary - Zava Athletics
