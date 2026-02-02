# Setup Guide

Complete installation and configuration instructions for the Zava Seasonal Storefront.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [Docker Deployment](#docker-deployment)
- [Troubleshooting](#troubleshooting)

---

## Prerequisites

Before installing, ensure you have:

- **Python 3.11+** - [Download Python](https://python.org/downloads/)
- **Git** - [Download Git](https://git-scm.com/downloads)
- **Azure OpenAI Access** - Required for AI features (image generation, semantic search)

### Azure OpenAI Requirements

You'll need access to the following Azure OpenAI deployments:

| Deployment | Model | Purpose |
|------------|-------|---------|
| `gpt-4.1-mini` | GPT-4.1 Mini | Image generation orchestration |
| `gpt-image-1` | DALL-E 3 | Hero/product image generation |
| `text-embedding-3-small` | Embeddings | Semantic search |

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/marlenezw/zava-seasonal-storefront.git
cd zava-seasonal-storefront
```

### 2. Create Virtual Environment

**macOS/Linux:**
```bash
python -m venv zava_copilot
source zava_copilot/bin/activate
```

**Windows:**
```powershell
python -m venv zava_copilot
zava_copilot\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- Flask & Flask-CORS (web server)
- Azure Identity (authentication)
- LangChain & OpenAI (AI services)
- python-dotenv (configuration)

---

## Configuration

### Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` with your Azure OpenAI credentials:

```env
# Azure OpenAI Configuration
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT=gpt-4.1-mini

# Optional: API Key (if not using Azure AD)
AZURE_OPENAI_API_KEY=your-api-key

# Server Configuration
PORT=5001
DEBUG=true
```

### Azure Authentication

The application supports two authentication methods:

#### Option 1: Azure AD (Recommended)
```bash
# Login to Azure CLI
az login

# Ensure your account has Cognitive Services User role
```

#### Option 2: API Key
Set `AZURE_OPENAI_API_KEY` in your `.env` file.

---

## Running the Application

### Development Server

```bash
# Activate virtual environment
source zava_copilot/bin/activate  # or zava_copilot\Scripts\activate on Windows

# Run the server
python server.py
```

The server starts at `http://localhost:5001`

### Available Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main storefront |
| `/api/search` | POST | Semantic product search |
| `/api/season` | POST | Trigger seasonal update (SSE stream) |
| `/api/status` | GET | Check agent status |
| `/api/health` | GET | API health check |

---

## Docker Deployment

### Build the Image

```bash
docker build -t zava-storefront .
```

### Run the Container

```bash
docker run -p 5001:5001 \
  -e AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/ \
  -e AZURE_OPENAI_DEPLOYMENT=gpt-4.1-mini \
  zava-storefront
```

### Docker Compose (Optional)

```yaml
version: '3.8'
services:
  storefront:
    build: .
    ports:
      - "5001:5001"
    environment:
      - AZURE_OPENAI_ENDPOINT=${AZURE_OPENAI_ENDPOINT}
      - AZURE_OPENAI_DEPLOYMENT=${AZURE_OPENAI_DEPLOYMENT}
```

---

## Troubleshooting

### Common Issues

#### "Module not found" errors
```bash
# Ensure virtual environment is activated
source zava_copilot/bin/activate
pip install -r requirements.txt
```

#### Azure authentication failures
```bash
# Re-authenticate with Azure
az login
az account set --subscription <your-subscription-id>
```

#### Port already in use
```bash
# Use a different port
PORT=5002 python server.py
```

#### Image generation fails
- Verify `AZURE_OPENAI_ENDPOINT` is correct
- Ensure `gpt-image-1` deployment exists
- Check Azure quotas and rate limits

### Getting Help

- Check [GitHub Issues](https://github.com/marlenezw/zava-seasonal-storefront/issues)
- Review [API Documentation](api/endpoints.md)
- See [Brand Guidelines](guides/brand-guidelines.md) for design questions

---

## Next Steps

- [API Documentation](api/endpoints.md) - Learn about available APIs
- [Seasonal Updates Guide](guides/seasonal-updates.md) - Update the storefront theme
- [Image Generation Guide](guides/image-generation.md) - Generate product images
