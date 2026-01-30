# Flask & Python Instructions

These instructions apply to the Python backend code (server.py and skill agents).

## Python Version
- Python 3.11+

## Code Style

### Imports
```python
# Standard library first
import json
import os
import sys
from pathlib import Path

# Third-party packages
from flask import Flask, request, jsonify, Response
from flask_cors import CORS

# Local imports
from .image_gen import generate_hero_image
```

### Type Hints
```python
def process_season(season: str) -> dict:
    """Process a season update request."""
    return {"status": "success", "season": season}
```

### Docstrings
```python
def generate_events(season: str):
    """
    Run the seasonal agent and yield Server-Sent Events.
    
    Args:
        season: The season string (e.g., "Winter 2026")
        
    Yields:
        SSE formatted strings with agent progress
    """
```

### Path Handling
```python
# Always use pathlib
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent
CONFIG_PATH = PROJECT_ROOT / "data" / "seasonal-config.json"

# Check existence
if CONFIG_PATH.exists():
    config = json.loads(CONFIG_PATH.read_text())
```

## Flask Patterns

### Route Definition
```python
@app.route('/api/season', methods=['POST'])
def update_season():
    """Trigger a seasonal update."""
    data = request.get_json()
    season = data.get('season')
    
    if not season:
        return jsonify({"error": "Season is required"}), 400
    
    # Process request...
    return jsonify({"status": "success"})
```

### Server-Sent Events
```python
def generate_events(season: str):
    """Generator for SSE streaming."""
    yield f'data: {json.dumps({"type": "start"})}\n\n'
    
    # Do work...
    
    yield f'data: {json.dumps({"type": "complete"})}\n\n'

@app.route('/api/stream')
def stream():
    return Response(
        generate_events(),
        mimetype='text/event-stream',
        headers={
            'Cache-Control': 'no-cache',
            'Connection': 'keep-alive',
            'X-Accel-Buffering': 'no'
        }
    )
```

### Static File Serving
```python
from flask import send_from_directory

STOREFRONT_DIR = Path(__file__).parent / "zava-storefront"

@app.route('/')
def index():
    return send_from_directory(STOREFRONT_DIR, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory(STOREFRONT_DIR, path)
```

## Subprocess Handling

```python
import subprocess

# For unbuffered output streaming
env = os.environ.copy()
env['PYTHONUNBUFFERED'] = '1'

process = subprocess.Popen(
    [sys.executable, '-u', script_path, arg],
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
    bufsize=1,
    env=env
)

for line in iter(process.stdout.readline, ''):
    yield line.strip()
```

## Error Handling

```python
try:
    result = risky_operation()
except FileNotFoundError:
    return jsonify({"error": "File not found"}), 404
except Exception as e:
    app.logger.error(f"Unexpected error: {e}")
    return jsonify({"error": "Internal server error"}), 500
```

## Environment Variables

```python
import os

# With defaults
AZURE_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT", "")
PORT = int(os.getenv("PORT", "5001"))

# Required (fail if missing)
API_KEY = os.environ["API_KEY"]  # Raises KeyError if missing
```

## Key Files

| File | Purpose |
|------|---------|
| `server.py` | Main Flask application |
| `.github/skills/*/agent.py` | Skill automation scripts |
| `requirements.txt` | Python dependencies |
| `Dockerfile` | Container configuration |
