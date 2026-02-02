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

#### POST /api/seasonal-update

Triggers a seasonal storefront update. Generates new hero banner and updates configuration.

**Request Body:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| season | string | Yes | Season name (e.g., "Winter 2026") |

**Example Request:**
```bash
curl -X POST http://localhost:5001/api/seasonal-update \
  -H "Content-Type: application/json" \
  -d '{"season": "Summer 2026"}'
```

**Example Response:**
```json
{
  "status": "success",
  "message": "Seasonal update completed",
  "season": "Summer 2026"
}
```

---

#### GET /api/stream-seasonal-update

Server-Sent Events (SSE) endpoint for streaming seasonal update progress.

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| season | string | Yes | Season name |

**Example:**
```javascript
const eventSource = new EventSource('/api/stream-seasonal-update?season=Summer%202026');

eventSource.onmessage = (event) => {
  const data = JSON.parse(event.data);
  console.log(data.type, data.message);
};

eventSource.onerror = () => {
  eventSource.close();
};
```

**Event Types:**
| Type | Description |
|------|-------------|
| `start` | Update process started |
| `progress` | Progress message |
| `complete` | Update finished successfully |
| `error` | Error occurred |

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
| `/api/seasonal-update` | 10 requests/hour |

---

## See Also

- [Semantic Search Documentation](search.md)
- [Setup Guide](../setup.md)
