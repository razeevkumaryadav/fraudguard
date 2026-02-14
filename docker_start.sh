#!/bin/bash

# FraudGuard - Local Docker Quick Start Script

set -e

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo "========================================="
echo "  FraudGuard - Local Docker Setup"
echo "========================================="
echo ""

# Function to print colored output
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}ℹ $1${NC}"
}

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    print_error "Docker not found!"
    echo ""
    echo "Please install Docker Desktop first:"
    echo "  Windows/Mac: https://www.docker.com/products/docker-desktop"
    echo "  Linux: https://docs.docker.com/engine/install/"
    echo ""
    exit 1
fi

print_success "Docker found: $(docker --version)"

# Check if Docker is running
if ! docker info &> /dev/null; then
    print_error "Docker daemon is not running!"
    echo ""
    echo "Please start Docker Desktop and try again."
    echo ""
    exit 1
fi

print_success "Docker daemon is running"

# Check if docker-compose is available
if ! command -v docker-compose &> /dev/null; then
    print_error "docker-compose not found!"
    echo ""
    echo "Please install docker-compose:"
    echo "  https://docs.docker.com/compose/install/"
    echo ""
    exit 1
fi

print_success "docker-compose found: $(docker-compose --version)"

# Check if we're in the right directory
if [ ! -f "manage.py" ] || [ ! -f "Dockerfile" ]; then
    print_error "Not in fraudguard_web directory!"
    echo ""
    echo "Please run this script from the fraudguard_web folder:"
    echo "  cd fraudguard_web"
    echo "  ./docker_start.sh"
    echo ""
    exit 1
fi

print_success "In correct directory"
echo ""

# Menu
echo "What would you like to do?"
echo ""
echo "1) Build and start application (first time)"
echo "2) Start application (already built)"
echo "3) Stop application"
echo "4) View logs"
echo "5) Clean rebuild (remove everything and rebuild)"
echo "6) Execute shell in container"
echo "7) Run Django management command"
echo "8) Exit"
echo ""
read -p "Enter choice [1-8]: " choice

case $choice in
    1)
        print_info "Building Docker image (this may take 5-10 minutes)..."
        docker-compose build
        
        if [ $? -eq 0 ]; then
            print_success "Build complete!"
            echo ""
            print_info "Starting application..."
            docker-compose up -d
            
            if [ $? -eq 0 ]; then
                echo ""
                print_success "Application started successfully!"
                echo ""
                echo "==========================================="
                echo "  Access your application at:"
                echo "  http://localhost:8000"
                echo "==========================================="
                echo ""
                echo "Useful commands:"
                echo "  View logs:  docker-compose logs -f"
                echo "  Stop app:   docker-compose down"
                echo ""
                
                # Wait a moment for container to start
                sleep 3
                
                # Check if container is running
                if docker-compose ps | grep -q "Up"; then
                    print_success "Container is running!"
                    echo ""
                    print_info "Opening http://localhost:8000 in 5 seconds..."
                    sleep 5
                    
                    # Try to open browser (platform-specific)
                    if [[ "$OSTYPE" == "darwin"* ]]; then
                        open http://localhost:8000
                    elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
                        xdg-open http://localhost:8000 2>/dev/null || echo "Please open http://localhost:8000 in your browser"
                    else
                        echo "Please open http://localhost:8000 in your browser"
                    fi
                else
                    print_error "Container failed to start. Check logs:"
                    echo "  docker-compose logs"
                fi
            else
                print_error "Failed to start application"
            fi
        else
            print_error "Build failed"
        fi
        ;;
        
    2)
        print_info "Starting application..."
        docker-compose up -d
        
        if [ $? -eq 0 ]; then
            echo ""
            print_success "Application started!"
            echo ""
            echo "Access at: http://localhost:8000"
            echo ""
            echo "View logs: docker-compose logs -f"
        else
            print_error "Failed to start. Try rebuilding (option 1)"
        fi
        ;;
        
    3)
        print_info "Stopping application..."
        docker-compose down
        
        if [ $? -eq 0 ]; then
            print_success "Application stopped"
        fi
        ;;
        
    4)
        print_info "Showing logs (press Ctrl+C to exit)..."
        echo ""
        docker-compose logs -f
        ;;
        
    5)
        print_info "This will remove all containers, images, and volumes."
        read -p "Are you sure? (y/n) " -n 1 -r
        echo ""
        
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            print_info "Stopping containers..."
            docker-compose down -v
            
            print_info "Removing images..."
            docker rmi fraudguard_web 2>/dev/null || true
            
            print_info "Rebuilding (this may take 5-10 minutes)..."
            docker-compose build --no-cache
            
            if [ $? -eq 0 ]; then
                print_success "Rebuild complete!"
                echo ""
                print_info "Starting application..."
                docker-compose up -d
                
                if [ $? -eq 0 ]; then
                    print_success "Application started!"
                    echo "Access at: http://localhost:8000"
                fi
            else
                print_error "Build failed"
            fi
        else
            print_info "Cancelled"
        fi
        ;;
        
    6)
        print_info "Opening shell in container..."
        print_info "(Type 'exit' to leave the container shell)"
        echo ""
        docker-compose exec web /bin/bash
        ;;
        
    7)
        echo ""
        read -p "Enter Django management command (e.g., 'migrate', 'createsuperuser'): " cmd
        
        if [ -n "$cmd" ]; then
            print_info "Running: python manage.py $cmd"
            docker-compose exec web python manage.py $cmd
        else
            print_error "No command provided"
        fi
        ;;
        
    8)
        print_info "Goodbye!"
        exit 0
        ;;
        
    *)
        print_error "Invalid choice"
        exit 1
        ;;
esac
