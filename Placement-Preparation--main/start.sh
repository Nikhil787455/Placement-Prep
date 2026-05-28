#!/usr/bin/env bash

echo "🚀 Starting CareerCraft..."

# Kill any existing processes on ports 8000, 3000, 3001, 3002
echo "🧹 Cleaning up existing processes..."
lsof -ti:8000,3000,3001,3002 | xargs kill -9 2>/dev/null || true
sleep 2

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.10+ first."
    exit 1
fi

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 18+ first."
    exit 1
fi

echo "📦 Setting up backend..."

# Create backend virtual environment if it doesn't exist
if [ ! -d "backend_venv" ]; then
    python3 -m venv backend_venv
fi

# Activate virtual environment and install dependencies
source backend_venv/bin/activate
pip install -r backend/requirements.txt

# Start backend in background
echo "🔧 Starting backend server on http://localhost:8000"
PYTHONPATH=backend uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

# Wait a moment for backend to start
sleep 3

echo "🎨 Setting up frontend..."

# Install frontend dependencies if needed
if [ ! -d "frontend/node_modules" ]; then
    cd frontend
    npm install
    cd ..
fi

# Start frontend in background
echo "🌐 Starting frontend server on http://localhost:3000"
cd frontend
npm run dev &
FRONTEND_PID=$!

# Wait for services to start
sleep 5

echo ""
echo "✅ CareerCraft is running!"
echo "   📊 Backend API: http://localhost:8000"
echo "   🎨 Frontend App: http://localhost:3000"
echo "   📚 API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop all services"

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Stopping services..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    echo "✅ All services stopped"
    exit 0
}

# Set trap to cleanup on Ctrl+C
trap cleanup SIGINT SIGTERM

# Wait for background processes
wait
