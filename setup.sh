#!/bin/bash

# AI Research Agent Setup Script

echo "🚀 Setting up AI Research Agent..."

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📚 Installing dependencies..."
pip install -r requirements.txt

# Check if .env exists, if not create from example
if [ ! -f "config/.env" ]; then
    echo "⚙️ Creating configuration file..."
    cp config/.env.example config/.env
    echo "⚠️  Please edit config/.env and add your OpenAI API key"
fi

# Create data directory if it doesn't exist
mkdir -p data

echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit config/.env and add your OpenAI API key"
echo "2. Run the agent with: python run.py"
echo "3. Open http://localhost:8800 in your browser"
