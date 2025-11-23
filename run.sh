#!/bin/bash

# WebTraffic Monitor - Quick Start Script

echo "🚀 Starting WebTraffic Monitor..."

# Check if data directory exists
if [ ! -d "data" ]; then
    echo "📁 Creating data directory..."
    mkdir -p data
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "🐍 Creating virtual environment..."
    python3 -m venv venv

    echo "📦 Installing dependencies..."
    source venv/bin/activate
    pip install -r requirements.txt
else
    source venv/bin/activate
fi

# Navigate to backend directory
cd backend

echo "✅ Starting server on http://localhost:8000"
echo "📊 Dashboard available at http://localhost:8000/dashboard"
echo "📚 API docs available at http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Run the application
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
