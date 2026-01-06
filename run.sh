#!/bin/bash

# Kill any existing processes on these ports
pkill -f "uvicorn app.main:app"
pkill -f "streamlit run"

# Wait a moment
sleep 2

# Start FastAPI backend in background
echo "Starting FastAPI backend on port 8002..."
./venv/bin/uvicorn app.main:app --reload --host 0.0.0.0 --port 8002 &
BACKEND_PID=$!

# Wait a moment for backend to start
sleep 3

# Start Streamlit frontend
echo "Starting Streamlit frontend on port 8503..."
./venv/bin/streamlit run frontend/app.py --server.port 8503 --server.address 0.0.0.0 &
FRONTEND_PID=$!

echo "Backend running on http://localhost:8002"
echo "Frontend running on http://localhost:8503"
echo "Press Ctrl+C to stop both services"

# Wait for user to stop
wait