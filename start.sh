#!/bin/bash

# AI Agent Orchestration System - Development Startup Script
# This script starts both backend and frontend development servers

set -e

echo "🚀 Starting AI Agent Orchestration System v2.0"
echo "=============================================="

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Check prerequisites
echo "🔍 Checking prerequisites..."

if ! command_exists python3; then
    echo "❌ Python 3 is not installed. Please install Python 3.11 or later."
    exit 1
fi

if ! command_exists node; then
    echo "❌ Node.js is not installed. Please install Node.js 18 or later."
    exit 1
fi

if ! command_exists npm; then
    echo "❌ npm is not installed. Please install npm."
    exit 1
fi

echo "✅ Prerequisites check passed"

# Function to start backend
start_backend() {
    echo "🐍 Starting backend server..."
    cd backend
    
    # Check if virtual environment exists
    if [ ! -d ".venv" ]; then
        echo "📦 Creating virtual environment..."
        python3 -m venv .venv
    fi
    
    # Activate virtual environment
    source .venv/bin/activate
    
    # Install dependencies if requirements.txt is newer than the last install
    if [ ! -f ".venv/installed" ] || [ "requirements.txt" -nt ".venv/installed" ]; then
        echo "📦 Installing Python dependencies..."
        pip install -r requirements.txt
        touch .venv/installed
    fi
    
    # Check if .env exists
    if [ ! -f ".env" ]; then
        echo "⚠️  .env file not found. Copying from .env.example..."
        cp .env.example .env
        echo "📝 Please edit .env with your Google and OpenAI credentials"
        echo "   - GOOGLE_CLIENT_ID"
        echo "   - GOOGLE_CLIENT_SECRET" 
        echo "   - OPENAI_API_KEY"
        read -p "Press Enter after configuring .env file..."
    fi
    
    echo "🌐 Starting FastAPI server on http://localhost:8000"
    uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &
    BACKEND_PID=$!
    
    cd ..
}

# Function to start frontend
start_frontend() {
    echo "⚛️  Starting frontend server..."
    cd frontend
    
    # Install dependencies if package.json is newer than node_modules
    if [ ! -d "node_modules" ] || [ "package.json" -nt "node_modules" ]; then
        echo "📦 Installing Node.js server..."
        npm install
    fi
    
    # Check if .env.local exists
    if [ ! -f ".env.local" ]; then
        echo "📝 Creating .env.local..."
        echo "REACT_APP_API_BASE=http://localhost:8000" > .env.local
    fi
    
    echo "🌐 Starting React server on http://localhost:3000"
    npm start &
    FRONTEND_PID=$!
    
    cd ..
}

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Shutting down servers..."
    if [ ! -z "$BACKEND_PID" ]; then
        kill $BACKEND_PID 2>/dev/null || true
    fi
    if [ ! -z "$FRONTEND_PID" ]; then
        kill $FRONTEND_PID 2>/dev/null || true
    fi
    echo "👋 Goodbye!"
    exit 0
}

# Set trap to cleanup on script exit
trap cleanup INT TERM EXIT

# Start both servers
start_backend
sleep 3  # Give backend time to start
start_frontend

echo ""
echo "🎉 AI Agent Orchestration System is running!"
echo "============================================"
echo "📱 Frontend: http://localhost:3000"
echo "🔧 Backend:  http://localhost:8000"
echo "📚 API Docs: http://localhost:8000/api/docs"
echo ""
echo "💡 To get started:"
echo "   1. Visit http://localhost:3000"
echo "   2. Click 'Connect Google' to authenticate"
echo "   3. Start chatting with the AI agent!"
echo ""
echo "Press Ctrl+C to stop all servers"

# Wait for user to interrupt
wait