#!/usr/bin/env bash

# Flight Delay Prediction App - Quick Start Script

echo "✈️  Flight Delay Prediction App"
echo "================================"
echo

# Check if Python is available
if ! command -v python &> /dev/null; then
    echo "❌ Python is not installed or not in PATH"
    exit 1
fi

# Function to install dependencies
install_deps() {
    echo "📦 Installing dependencies..."
    pip install -r requirements.txt
    echo "✅ Dependencies installed"
    echo
}

# Function to train model
train_model() {
    echo "🤖 Training machine learning model..."
    cd model
    python train_flight_delay_model.py
    cd ..
    echo "✅ Model training complete"
    echo
}

# Function to start API
start_api() {
    echo "🚀 Starting API server..."
    echo "📍 API will be available at: http://localhost:5000"
    echo "⏹️  Press CTRL+C to stop"
    echo
    cd api
    python app.py
}

# Function to start frontend
start_frontend() {
    echo "🌐 Starting frontend server..."
    echo "📍 Frontend will be available at: http://localhost:8080"
    echo "⏹️  Press CTRL+C to stop"
    echo
    cd frontend
    python -m http.server 8080
}

# Main menu
case "${1:-}" in
    "install")
        install_deps
        ;;
    "train")
        train_model
        ;;
    "api")
        start_api
        ;;
    "frontend")
        start_frontend
        ;;
    "setup")
        install_deps
        train_model
        ;;
    *)
        echo "Usage: $0 {install|train|api|frontend|setup}"
        echo
        echo "Commands:"
        echo "  install   - Install Python dependencies"
        echo "  train     - Train the machine learning model"
        echo "  api       - Start the API server"
        echo "  frontend  - Start the frontend server"
        echo "  setup     - Install dependencies and train model"
        echo
        echo "Quick Start:"
        echo "  1. $0 setup      # Install deps and train model"
        echo "  2. $0 api        # Start API (in terminal 1)"
        echo "  3. $0 frontend   # Start frontend (in terminal 2)"
        ;;
esac