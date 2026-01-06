#!/bin/bash

echo "Starting Shop Management System with MongoDB..."
echo "Make sure MongoDB is running on localhost:27017"

# Kill any existing processes
pkill -f "uvicorn app.main:app" 2>/dev/null
pkill -f "streamlit run" 2>/dev/null

sleep 2

# Start FastAPI backend
echo "Starting FastAPI backend on port 8004..."
python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8004 &
BACKEND_PID=$!

# Wait for backend to start
sleep 3

# Start Streamlit frontend
echo "Starting Streamlit frontend on port 8505..."
python3 -m streamlit run frontend/app.py --server.port 8505 --server.address 0.0.0.0 &
FRONTEND_PID=$!

echo ""
echo "✅ Backend running on: http://localhost:8004"
echo "✅ Frontend running on: http://localhost:8505"
echo "✅ API docs available at: http://localhost:8004/docs"
echo ""
echo "Press Ctrl+C to stop both services"

# Function to cleanup on exit
cleanup() {
    echo "Stopping services..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    exit 0
}

# Set trap to cleanup on script exit
trap cleanup SIGINT SIGTERM

# Wait for processes
wait