#!/bin/bash
# Start both the storefront and API server for Zava

echo "🚀 Starting Zava Seasonal Storefront..."
echo ""

# Start the storefront server in background
cd zava-storefront
python -m http.server 3000 &
STOREFRONT_PID=$!
cd ..

echo "✅ Storefront running at http://localhost:3000"

# Start the API server (foreground so we can see logs)
echo "✅ API server starting at http://localhost:5001"
echo ""
python server.py

# Clean up storefront when API server stops
kill $STOREFRONT_PID 2>/dev/null
