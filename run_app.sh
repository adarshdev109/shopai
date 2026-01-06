#!/bin/bash

echo "🚀 Starting Shop Management System with MongoDB"
echo "📊 Database: MongoDB (localhost:27017)"
echo ""

# Kill existing processes
pkill -f "uvicorn app.main:app" 2>/dev/null
pkill -f "streamlit run" 2>/dev/null
sleep 2

# Start backend
echo "🔧 Starting FastAPI Backend..."
python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

# Wait for backend
sleep 4

# Start frontend  
echo "🎨 Starting Streamlit Frontend..."
python3 -m streamlit run frontend/app.py --server.port 8501 --server.address 0.0.0.0 &
FRONTEND_PID=$!

echo ""
echo "✅ Backend: http://localhost:8000"
echo "✅ Frontend: http://localhost:8501" 
echo "✅ API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop"

# Cleanup function
cleanup() {
    echo "🛑 Stopping services..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    exit 0
}

trap cleanup SIGINT SIGTERM
wait