#!/bin/bash

# Cosmic CoWork AI - Linux/Mac Setup Script
# Run this script to install dependencies and set up the project

echo ""
echo "🌌 Cosmic CoWork AI - Setup"
echo "============================"
echo ""

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 not found. Please install Python 3.10 or higher"
    exit 1
fi

echo "✅ Python found: $(python3 --version)"
echo ""

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Install requirements
echo "📚 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "✅ Setup completed successfully!"
echo ""
echo "Next steps:"
echo "1. Activate virtual environment: source venv/bin/activate"
echo "2. Configure your topic in config.json"
echo "3. Set up your local LLM server (optional)"
echo "4. Run the CLI: python cosmic_cli.py"
echo "5. Or run pipeline: python run.py"
echo ""
echo "For scheduling with cron:"
echo "   bash setup_cron.sh"
echo ""
