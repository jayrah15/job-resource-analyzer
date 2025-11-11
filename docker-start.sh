#!/bin/bash
# Quick start script for Docker on Linux/Mac

echo "Job Resource Analyzer - Docker Quick Start"
echo "=========================================="
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found!"
    echo ""
    echo "Creating .env from template..."
    cp .env.example .env
    echo "✅ Created .env file"
    echo ""
    echo "⚠️  IMPORTANT: Please edit .env and add your API keys:"
    echo "   - OPENAI_API_KEY"
    echo "   - FIRECRAWL_API_KEY"
    echo "   - SERP_API_KEY"
    echo ""
    read -p "Press Enter once you've added your API keys..."
fi

echo "🐳 Starting Docker containers..."
docker-compose up --build

echo ""
echo "✅ Application started!"
echo "📍 API: http://localhost:8000"
echo "📚 Docs: http://localhost:8000/docs"

