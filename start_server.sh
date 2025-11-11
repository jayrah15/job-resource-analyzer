#!/bin/bash
echo "Starting Job Resource Analyzer API..."
echo ""
echo "API will be available at: http://localhost:8000"
echo "Interactive docs at: http://localhost:8000/docs"
echo ""

source venv/bin/activate
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload

