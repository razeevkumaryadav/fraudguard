#!/bin/bash

# FraudGuard Development Helper Script

echo "======================================="
echo "  FraudGuard Setup & Development"
echo "======================================="
echo ""

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Check Python version
echo "🔍 Checking Python version..."
if command_exists python3; then
    PYTHON_VERSION=$(python3 --version)
    echo "✓ Found: $PYTHON_VERSION"
else
    echo "✗ Python 3 not found. Please install Python 3.11+"
    exit 1
fi

echo ""
echo "Select an option:"
echo "1) Setup local development environment"
echo "2) Run development server"
echo "3) Run with Docker"
echo "4) Run tests (future)"
echo "5) Exit"
echo ""
read -p "Enter choice [1-5]: " choice

case $choice in
    1)
        echo ""
        echo "📦 Setting up local development environment..."
        echo ""
        
        # Create virtual environment
        if [ ! -d "venv" ]; then
            echo "Creating virtual environment..."
            python3 -m venv venv
        fi
        
        # Activate virtual environment
        echo "Activating virtual environment..."
        source venv/bin/activate
        
        # Upgrade pip
        echo "Upgrading pip..."
        pip install --upgrade pip
        
        # Install dependencies
        echo "Installing dependencies..."
        pip install -r requirements.txt
        
        # Make migrations
        echo "Creating database migrations..."
        python manage.py makemigrations
        python manage.py migrate
        
        # Collect static files
        echo "Collecting static files..."
        python manage.py collectstatic --noinput
        
        echo ""
        echo "✓ Setup complete!"
        echo ""
        echo "To activate the environment in the future, run:"
        echo "  source venv/bin/activate"
        echo ""
        echo "Then start the server with:"
        echo "  python manage.py runserver"
        ;;
        
    2)
        echo ""
        echo "🚀 Starting development server..."
        echo ""
        
        # Activate virtual environment if it exists
        if [ -d "venv" ]; then
            source venv/bin/activate
        fi
        
        # Run migrations
        python manage.py migrate
        
        # Start server
        echo ""
        echo "Starting Django development server..."
        echo "Access the application at: http://127.0.0.1:8000"
        echo ""
        python manage.py runserver
        ;;
        
    3)
        echo ""
        echo "🐳 Running with Docker..."
        echo ""
        
        # Check if docker is installed
        if ! command_exists docker; then
            echo "✗ Docker not found. Please install Docker first."
            exit 1
        fi
        
        # Check if docker-compose is installed
        if ! command_exists docker-compose; then
            echo "✗ docker-compose not found. Please install docker-compose first."
            exit 1
        fi
        
        echo "Building Docker image..."
        docker-compose build
        
        echo ""
        echo "Starting Docker container..."
        docker-compose up
        ;;
        
    4)
        echo ""
        echo "🧪 Running tests..."
        echo "(Test suite not yet implemented)"
        ;;
        
    5)
        echo ""
        echo "Goodbye!"
        exit 0
        ;;
        
    *)
        echo ""
        echo "Invalid choice. Please run the script again."
        exit 1
        ;;
esac
