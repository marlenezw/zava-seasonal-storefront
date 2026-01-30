"""
Zava Season Agent API Server
Provides a REST API for the chat widget to trigger seasonal updates.
Also serves the static storefront files.
"""
import json
import subprocess
import sys
import os
import re
from pathlib import Path
from flask import Flask, request, Response, jsonify, send_from_directory
from flask_cors import CORS

PROJECT_ROOT = Path(__file__).parent
STOREFRONT_DIR = PROJECT_ROOT / "zava-storefront"
AGENT_PATH = PROJECT_ROOT / ".github" / "skills" / "seasonal-changes" / "agent.py"

app = Flask(__name__, static_folder=str(STOREFRONT_DIR), static_url_path='')
CORS(app)  # Enable CORS for frontend requests

# Lines to filter out (noise)
FILTER_PATTERNS = [
    r'^\d{4}-\d{2}-\d{2}',  # Timestamp logs
    r'^INFO:',
    r'^DEBUG:',
    r'^WARNING:',
    r'ManagedIdentityCredential',
    r'DefaultAzureCredential',
    r'Request URL:',
    r'Request method:',
    r'Request headers:',
    r'User-Agent:',
    r'No body was attached',
    r'HTTP Request:',
    r'azure',
    r'token',
    r'credential',
    r'IMDS',
    r'^\s*$',  # Empty lines
    r'^={5,}$',  # Separator lines with only =
    r'^Result:',  # Final JSON result
    r'^\{',  # JSON lines
    r'^\}',
    r'environment configuration',
]


def should_filter(line: str) -> bool:
    """Check if line should be filtered out."""
    for pattern in FILTER_PATTERNS:
        if re.search(pattern, line, re.IGNORECASE):
            return True
    return False


def generate_events(season: str):
    """
    Run the seasonal agent and yield Server-Sent Events.
    """
    yield f'data: {json.dumps({"type": "skill", "name": "seasonal-changes", "message": "Invoking seasonal-changes skill..."})}\n\n'
    yield f'data: {json.dumps({"type": "step", "message": f"Season: {season}"})}\n\n'
    
    # Run the agent with unbuffered output
    env = os.environ.copy()
    env['PYTHONUNBUFFERED'] = '1'
    
    try:
        process = subprocess.Popen(
            [sys.executable, '-u', str(AGENT_PATH), season],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            cwd=str(PROJECT_ROOT),
            env=env
        )
        
        for line in iter(process.stdout.readline, ''):
            line = line.strip()
            if not line:
                continue
            
            # Filter out noisy logs
            if should_filter(line):
                continue
            
            # Parse and categorize the output
            event = parse_agent_line(line)
            if event and event.get("message"):
                yield f'data: {json.dumps(event)}\n\n'
        
        process.wait()
        
        if process.returncode == 0:
            yield f'data: {json.dumps({"type": "complete", "message": "Seasonal update complete! Refreshing page..."})}\n\n'
        else:
            yield f'data: {json.dumps({"type": "error", "message": f"Agent exited with code {process.returncode}"})}\n\n'
            
    except Exception as e:
        yield f'data: {json.dumps({"type": "error", "message": str(e)})}\n\n'


def parse_agent_line(line: str) -> dict:
    """
    Parse agent output and categorize it.
    """
    # Skip separator lines
    if line.startswith('==') and line.endswith('=='):
        return None
    if line == 'SEASONAL UPDATE COMPLETE':
        return {"type": "success", "message": "✅ Seasonal update complete!"}
    
    # Check for step indicators
    if line.startswith('✅'):
        # Extract the step info
        return {"type": "success", "message": line}
    elif line.startswith('❌'):
        return {"type": "error", "message": line}
    elif line.startswith('🎨'):
        return {"type": "tool", "name": "image_generation", "message": line}
    elif line.startswith('📝'):
        return {"type": "tool", "name": "config_update", "message": line}
    elif line.startswith('💾'):
        return {"type": "tool", "name": "version_backup", "message": line}
    elif line.startswith('⏭️'):
        return {"type": "info", "message": line}
    elif 'Step' in line and ':' in line:
        return {"type": "step", "message": line}
    elif line.startswith('SEASONAL UPDATE:'):
        return {"type": "skill", "name": "seasonal-changes", "message": line}
    elif line.startswith('Season key:'):
        return {"type": "info", "message": f"📋 {line}"}
    elif line.startswith('Preview:'):
        return {"type": "info", "message": f"🌐 {line}"}
    elif 'Accent Color:' in line or 'Hero:' in line or 'Products Updated:' in line:
        return {"type": "info", "message": f"📊 {line}"}
    elif line.startswith('   '):
        # Indented detail lines
        return {"type": "info", "message": line.strip()}
    else:
        # Skip other lines
        return None


@app.route('/api/season', methods=['POST'])
def update_season():
    """
    Trigger a seasonal update.
    
    Request body: { "season": "Winter 2026" }
    Response: Server-Sent Events stream of agent progress
    """
    data = request.get_json()
    season = data.get('season')
    
    if not season:
        return jsonify({"error": "Season is required"}), 400
    
    return Response(
        generate_events(season),
        mimetype='text/event-stream',
        headers={
            'Cache-Control': 'no-cache',
            'Connection': 'keep-alive',
            'X-Accel-Buffering': 'no'
        }
    )


@app.route('/api/status', methods=['GET'])
def status():
    """
    Check server status.
    """
    return jsonify({
        "status": "ok",
        "agent_path": str(AGENT_PATH),
        "agent_exists": AGENT_PATH.exists()
    })


@app.route('/api/search', methods=['POST'])
def search_products():
    """
    Semantic search for products.
    
    Request body: { "query": "womens summer clothes", "top_k": 5 }
    Response: { "query": "...", "results": [...] }
    """
    data = request.get_json()
    query = data.get('query', '').strip()
    top_k = data.get('top_k', 5)
    
    if not query:
        return jsonify({"error": "Query is required"}), 400
    
    # Import the semantic search skill
    skill_path = PROJECT_ROOT / ".github" / "skills" / "semantic-search"
    sys.path.insert(0, str(skill_path))
    
    try:
        from agent import search
        results = search(query, top_k=top_k)
        return jsonify({
            "query": query,
            "results": results
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        sys.path.pop(0)


@app.route('/')
def index():
    """
    Serve the storefront homepage.
    """
    return send_from_directory(STOREFRONT_DIR, 'index.html')


@app.route('/<path:path>')
def serve_static(path):
    """
    Serve static files from the storefront directory.
    """
    file_path = STOREFRONT_DIR / path
    if file_path.exists() and file_path.is_file():
        return send_from_directory(STOREFRONT_DIR, path)
    # For SPA routing, return index.html for unknown paths
    return send_from_directory(STOREFRONT_DIR, 'index.html')


@app.route('/api/health')
def health():
    """
    Health check endpoint for the API.
    """
    return jsonify({
        "service": "Zava Seasonal Storefront",
        "version": "1.0.0",
        "endpoints": {
            "GET /": "Storefront homepage",
            "POST /api/season": "Trigger seasonal update",
            "GET /api/status": "Check agent status",
            "GET /api/health": "API health check"
        }
    })


if __name__ == '__main__':
    print("=" * 50)
    print("Zava Seasonal Storefront Server")
    print("=" * 50)
    print(f"Storefront: {STOREFRONT_DIR}")
    print(f"Agent path: {AGENT_PATH}")
    print(f"Agent exists: {AGENT_PATH.exists()}")
    print()
    print("Starting server on http://localhost:5001")
    print("Press Ctrl+C to stop")
    print("=" * 50)
    
    app.run(host='0.0.0.0', port=5001, debug=True, threaded=True)
