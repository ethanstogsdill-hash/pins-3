#!/bin/bash
# Quick start script for Pinterest Analytics Dashboard

echo "🚀 Starting Pinterest Analytics Dashboard..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✅ Virtual environment created"
fi

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# Check if dependencies are installed
if [ ! -f "venv/installed" ]; then
    echo "📥 Installing dependencies..."
    pip install -r requirements.txt
    touch venv/installed
    echo "✅ Dependencies installed"
fi

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "⚙️  Creating .env file from template..."
    cp .env.example .env
    echo "✅ .env file created (Demo Mode enabled by default)"
fi

# Create exports directory if it doesn't exist
mkdir -p exports

echo ""
echo "✨ Starting dashboard..."
echo "📍 URL: http://localhost:8501"
echo "🎭 Demo Mode: Check the dashboard sidebar to switch modes"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Run Streamlit
streamlit run app.py
