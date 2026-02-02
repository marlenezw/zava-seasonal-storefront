# Zava Seasonal Storefront

> Smart fiber athletic wear for the modern athlete. **Go Ahead.**

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/flask-3.0+-green.svg)](https://flask.palletsprojects.com/)

## Overview

The Zava Seasonal Storefront is a dynamic e-commerce platform showcasing Zava's premium smart fiber athletic wear. The storefront automatically adapts to seasonal changes with AI-generated hero banners and product images.

## Features

- 🛒 **Dynamic Product Catalog** - Browse smart fiber athletic wear
- 🎨 **Seasonal Themes** - Auto-updating visuals for Winter, Spring, Summer, Fall
- 🔍 **Semantic Search** - AI-powered natural language product search
- 🖼️ **AI Image Generation** - Automated hero and product image creation
- 💬 **Chat Widget** - Interactive customer assistance

## Quick Start

```bash
# Clone the repository
git clone https://github.com/marlenezw/zava-seasonal-storefront.git
cd zava-seasonal-storefront

# Create virtual environment
python -m venv zava_copilot
source zava_copilot/bin/activate  # On Windows: zava_copilot\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your Azure OpenAI credentials

# Run the server
python server.py
```

Visit `http://localhost:5001` to view the storefront.

## Documentation

| Document | Description |
|----------|-------------|
| [Setup Guide](setup.md) | Detailed installation instructions |
| [API Documentation](api/endpoints.md) | Backend API reference |
| [Seasonal Updates Guide](guides/seasonal-updates.md) | How to update seasons |
| [Brand Guidelines](guides/brand-guidelines.md) | Zava brand compliance |
| [Changelog](CHANGELOG.md) | Version history |

## Project Structure

```
zava-seasonal-storefront/
├── server.py                 # Flask backend
├── requirements.txt          # Python dependencies
├── zava-storefront/          # Frontend
│   ├── index.html            # Main page
│   ├── css/styles.css        # Styling
│   ├── js/                   # JavaScript
│   ├── data/                 # JSON configs
│   └── images/               # Assets
├── .github/
│   ├── agents/               # Copilot agents
│   ├── skills/               # Automation skills
│   └── zava-brand-guide.md   # Brand guidelines
└── docs/                     # Documentation
```

## Tech Stack

- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Backend**: Python 3.11+, Flask
- **AI Services**: Azure OpenAI (GPT-4, DALL-E, Embeddings)
- **Deployment**: Docker, Azure Container Apps

## Brand Colors

| Color | Hex | Usage |
|-------|-----|-------|
| Black | `#0A0C0C` | Primary backgrounds |
| Slate | `#183D4C` | Secondary backgrounds |
| Light Blue | `#9EC9D9` | Accents, CTAs |
| White | `#FFFFFF` | Text on dark |

## Contributing

See [Contributing Guide](development/contributing.md) for details.

## License

This project is licensed under the MIT License - see the [LICENSE](../LICENSE) file for details.

---

**Zava** - Go Ahead. ™
