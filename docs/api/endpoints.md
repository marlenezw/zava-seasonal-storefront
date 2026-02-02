# API Endpoints

Complete documentation for the Zava Seasonal Storefront API.

## Table of Contents

- [Overview](#overview)
- [Authentication](#authentication)
- [Endpoints](#endpoints)
  - [Storefront](#storefront)
  - [Search API](#search-api)
  - [Seasonal Updates](#seasonal-updates)
- [Error Handling](#error-handling)

---

## Overview

The Zava Storefront API is a RESTful API built with Flask. All responses are in JSON format.

**Base URL:** `http://localhost:5001`

---

## Authentication

Currently, the API does not require authentication for read operations. Seasonal update operations may require authentication in production.

---

## Endpoints

### Storefront

#### GET /

Serves the main storefront HTML page.

**Response:** HTML page

---

#### GET /{path}

Serves static files (CSS, JS, images, data files).

**Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| path | string | Path to static file |

**Example:**
```bash
curl http://localhost:5001/css/styles.css
```

---

### Search API

#### POST /api/search

Performs semantic search on the product catalog using Azure OpenAI embeddings.

**Request Body:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| query | string | Yes | Natural language search query |
| top_k | integer | No | Number of results (default: 5) |

**Example Request:**
```bash
curl -X POST http://localhost:5001/api/search \
  -H "Content-Type: application/json" \
  -d '{"query": "warm winter jacket", "top_k": 3}'
```

**Example Response:**
```json
{
  "query": "warm winter jacket",
  "results": [
    {
      "name": "Insulated Ski Jacket",
      "category": "Outerwear",
      "unitPrice": 180.0,
      "imagePath": "images/products/insulated-ski-jacket.png",
      "score": 0.892
    },
    {
      "name": "Thermal Cycling Jacket",
      "category": "Outerwear",
      "unitPrice": 110.0,
      "imagePath": "images/products/thermal-cycling-jacket.png",
      "score": 0.847
    }
  ]
}
```

**Search Examples:**

| Query | Finds |
|-------|-------|
| "running shoes" | Lightweight Running Shoes |
| "cold weather gear" | Jackets, gloves, base layers |
| "workout tops" | Performance Tee, Training Hoodie |
| "gym bag" | Team Sports Backpack |
| "womens athletic wear" | Women's Tank, Leggings |

---

### Seasonal Updates

#### POST /api/season

Triggers a seasonal storefront update with Server-Sent Events streaming. Generates new hero banner, updates product images, and updates configuration.

**Request Body:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| season | string | Yes | Season name (e.g., "Winter 2026") |

**Example Request:**
```bash
curl -X POST http://localhost:5001/api/season \
  -H "Content-Type: application/json" \
  -d '{"season": "Summer 2026"}'
```

**Response:** Server-Sent Events (SSE) stream

The response streams progress events in real-time as the seasonal update executes.

**JavaScript Example:**
```javascript
fetch('/api/season', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ season: 'Summer 2026' })
})
.then(response => {
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  
  function read() {
    reader.read().then(({ done, value }) => {
      if (done) return;
      
      const chunk = decoder.decode(value);
      const lines = chunk.split('\n');
      
      lines.forEach(line => {
        if (line.startsWith('data: ')) {
          const data = JSON.parse(line.substring(6));
          console.log(data.type, data.message);
        }
      });
      
      read();
    });
  }
  
  read();
});
```

**Event Types:**
| Type | Description |
|------|-------------|
| `skill` | Skill invocation started |
| `step` | Processing step |
| `success` | Step completed successfully |
| `tool` | Tool usage (image_generation, config_update, version_backup) |
| `info` | Informational message |
| `complete` | Update finished successfully |
| `error` | Error occurred |

**Example Events:**
```
data: {"type": "skill", "name": "seasonal-changes", "message": "Invoking seasonal-changes skill..."}

data: {"type": "step", "message": "Season: Summer 2026"}

data: {"type": "success", "message": "✅ Step 1: Season configuration loaded"}

data: {"type": "tool", "name": "image_generation", "message": "🎨 Generating hero image..."}

data: {"type": "complete", "message": "Seasonal update complete! Refreshing page..."}
```

---

### Status and Health

#### GET /api/status

Check the status of the seasonal update agent.

**Example Request:**
```bash
curl http://localhost:5001/api/status
```

**Example Response:**
```json
{
  "status": "ok",
  "agent_path": "/home/runner/work/zava-seasonal-storefront/.github/skills/seasonal-changes/agent.py",
  "agent_exists": true
}
```

---

#### GET /api/health

Health check endpoint for monitoring and load balancers.

**Example Request:**
```bash
curl http://localhost:5001/api/health
```

**Example Response:**
```json
{
  "service": "Zava Seasonal Storefront",
  "version": "1.0.0",
  "endpoints": {
    "GET /": "Storefront homepage",
    "POST /api/season": "Trigger seasonal update",
    "GET /api/status": "Check agent status",
    "GET /api/health": "API health check"
  }
}
```

---

## Error Handling

### Error Response Format

```json
{
  "error": "Error message description",
  "status": 400
}
```

### HTTP Status Codes

| Code | Description |
|------|-------------|
| 200 | Success |
| 400 | Bad Request - Invalid parameters |
| 404 | Not Found - Resource doesn't exist |
| 500 | Internal Server Error |

### Common Errors

| Error | Cause | Solution |
|-------|-------|----------|
| "Season is required" | Missing season parameter | Include `season` in request body |
| "Search query is required" | Missing query parameter | Include `query` in request body |
| "Azure OpenAI error" | AI service issue | Check Azure credentials |

---

## Rate Limits

In production, the API may enforce rate limits:

| Endpoint | Limit |
|----------|-------|
| `/api/search` | 100 requests/minute |
| `/api/season` | 10 requests/hour |

---

## See Also

- [Seasonal Updates Guide](../guides/seasonal-updates.md)
- [Setup Guide](../setup.md)
