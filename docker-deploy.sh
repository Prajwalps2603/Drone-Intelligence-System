#!/bin/bash

# Docker Deployment Helper Script for Drone Intelligence System
# This script provides convenient commands for managing Docker containers

set -e

PROJECT_NAME="drone-intelligence-system"
COMPOSE_FILE="docker-compose.yml"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Helper functions
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠ $1${NC}"
}

# Check prerequisites
check_prerequisites() {
    print_info "Checking prerequisites..."
    
    if ! command -v docker &> /dev/null; then
        print_error "Docker is not installed. Please install Docker first."
        exit 1
    fi
    
    if ! command -v docker-compose &> /dev/null; then
        print_error "Docker Compose is not installed. Please install Docker Compose first."
        exit 1
    fi
    
    if [ ! -f ".env" ]; then
        print_warning ".env file not found. Creating from .env.example..."
        cp .env.example .env
        print_info "Please edit .env and add your OPENAI_API_KEY"
        exit 1
    fi
    
    print_success "Prerequisites check passed"
}

# Initialize database
init_database() {
    print_info "Initializing ChromaDB vector database..."
    
    if [ ! -d "data/chromadb" ] || [ -z "$(ls -A data/chromadb)" ]; then
        print_info "Running data ingestion..."
        python rag/ingest_data.py
        print_success "Database initialized"
    else
        print_info "Database already exists"
    fi
}

# Build containers
build() {
    print_info "Building Docker containers..."
    docker-compose build --no-cache
    print_success "Containers built successfully"
}

# Start services
start() {
    print_info "Starting services..."
    docker-compose up -d
    print_success "Services started"
    
    print_info "Waiting for services to be healthy..."
    sleep 5
    
    docker-compose ps
}

# Stop services
stop() {
    print_info "Stopping services..."
    docker-compose down
    print_success "Services stopped"
}

# Restart services
restart() {
    print_info "Restarting services..."
    docker-compose restart
    print_success "Services restarted"
}

# View logs
logs() {
    if [ -z "$1" ]; then
        docker-compose logs -f
    else
        docker-compose logs -f "$1"
    fi
}

# Check status
status() {
    print_info "Service status:"
    docker-compose ps
    
    echo ""
    print_info "Health checks:"
    docker inspect --format='Backend: {{.State.Health.Status}}' drone-intel-backend 2>/dev/null || echo "Backend: Not running"
    docker inspect --format='Frontend: {{.State.Health.Status}}' drone-intel-frontend 2>/dev/null || echo "Frontend: Not running"
    
    echo ""
    print_info "Access URLs:"
    echo "  Frontend: http://localhost"
    echo "  Backend API: http://localhost:8000"
    echo "  API Docs: http://localhost:8000/docs"
}

# Clean up
cleanup() {
    print_warning "This will remove all containers, networks, and optionally volumes."
    read -p "Are you sure? (y/N) " -n 1 -r
    echo
    
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        print_info "Cleaning up..."
        docker-compose down
        
        read -p "Remove volumes (database and uploads)? (y/N) " -n 1 -r
        echo
        
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            docker-compose down -v
            print_success "Containers, networks, and volumes removed"
        else
            print_success "Containers and networks removed (volumes preserved)"
        fi
    else
        print_info "Cleanup cancelled"
    fi
}

# Deploy (full setup)
deploy() {
    print_info "Starting full deployment..."
    
    check_prerequisites
    init_database
    build
    start
    
    echo ""
    print_success "Deployment complete!"
    status
}

# Show help
show_help() {
    echo "Docker Deployment Helper for Drone Intelligence System"
    echo ""
    echo "Usage: ./docker-deploy.sh [command]"
    echo ""
    echo "Commands:"
    echo "  deploy      - Full deployment (check, init, build, start)"
    echo "  build       - Build Docker images"
    echo "  start       - Start services"
    echo "  stop        - Stop services"
    echo "  restart     - Restart services"
    echo "  status      - Show service status and health"
    echo "  logs [svc]  - View logs (optionally for specific service)"
    echo "  init-db     - Initialize/reingest database"
    echo "  cleanup     - Remove containers and optionally volumes"
    echo "  help        - Show this help message"
    echo ""
    echo "Examples:"
    echo "  ./docker-deploy.sh deploy           # Full deployment"
    echo "  ./docker-deploy.sh logs backend     # View backend logs"
    echo "  ./docker-deploy.sh status           # Check status"
}

# Main script logic
case "${1:-help}" in
    deploy)
        deploy
        ;;
    build)
        build
        ;;
    start)
        start
        ;;
    stop)
        stop
        ;;
    restart)
        restart
        ;;
    status)
        status
        ;;
    logs)
        logs "$2"
        ;;
    init-db)
        init_database
        ;;
    cleanup)
        cleanup
        ;;
    help|--help|-h)
        show_help
        ;;
    *)
        print_error "Unknown command: $1"
        echo ""
        show_help
        exit 1
        ;;
esac
