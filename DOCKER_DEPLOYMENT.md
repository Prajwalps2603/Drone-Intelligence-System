# 🐳 Docker Deployment Guide

This guide explains how to deploy the Drone Intelligence System using Docker containers.

## 📋 Prerequisites

- Docker Engine 20.10+ or Docker Desktop
- Docker Compose 2.0+
- OpenAI API key

## 🏗️ Architecture

The deployment consists of two containers:

1. **Backend Container** - FastAPI application with RAG system
   - Python 3.10 slim image
   - Runs on port 8000
   - Includes ChromaDB vector database
   
2. **Frontend Container** - React dashboard
   - Multi-stage build (Node.js → Nginx)
   - Runs on port 80
   - Nginx serves static files and proxies API requests

## 🚀 Quick Start

### 1. Prepare Environment

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:

```env
OPENAI_API_KEY=sk-your-actual-api-key-here
```

### 2. Initialize Vector Database (First Time Only)

Before building containers, ensure the ChromaDB database is populated:

```bash
# Install dependencies locally (one-time setup)
pip install -r requirements.txt

# Ingest data into ChromaDB
python rag/ingest_data.py
```

This creates the `data/chromadb/` directory with indexed documents.

### 3. Build and Start Containers

```bash
# Build and start all services
docker-compose up -d --build

# View logs
docker-compose logs -f

# Check service status
docker-compose ps
```

### 4. Access the Application

- **Frontend Dashboard**: http://localhost
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## 🛠️ Docker Commands

### Start Services
```bash
docker-compose up -d
```

### Stop Services
```bash
docker-compose down
```

### Rebuild After Code Changes
```bash
docker-compose up -d --build
```

### View Logs
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f frontend
```

### Restart Services
```bash
# All services
docker-compose restart

# Specific service
docker-compose restart backend
```

### Execute Commands in Containers
```bash
# Access backend shell
docker-compose exec backend sh

# Run Python script in backend
docker-compose exec backend python scripts/some_script.py

# Access frontend shell
docker-compose exec frontend sh
```

## 📦 Container Details

### Backend Container

**Base Image**: `python:3.10-slim`

**Exposed Ports**: 
- 8000 (FastAPI application)

**Volumes**:
- `./data/chromadb:/app/data/chromadb` - Vector database persistence
- `./data/uploaded_documents:/app/data/uploaded_documents` - User uploads
- `./data/processed:/app/data/processed` - Processed datasets

**Environment Variables**:
- `OPENAI_API_KEY` - Required for AI features
- `PYTHONUNBUFFERED=1` - Real-time log output
- `ENVIRONMENT=production` - Application environment

**Health Check**: 
- Endpoint: `http://localhost:8000/docs`
- Interval: 30s
- Timeout: 10s
- Start period: 40s

### Frontend Container

**Base Images**: 
- Build stage: `node:18-alpine`
- Runtime stage: `nginx:alpine`

**Exposed Ports**: 
- 80 (HTTP)

**Features**:
- Multi-stage build for optimized image size
- Nginx with gzip compression
- Reverse proxy to backend API
- Static asset caching
- WebSocket support

**Health Check**: 
- Endpoint: `http://localhost/`
- Interval: 30s
- Timeout: 10s

## 🔧 Configuration

### Nginx Configuration

The `nginx.conf` file configures:
- Static file serving
- API proxying to backend (`/api/*` → `http://backend:8000/`)
- WebSocket support (`/ws` → `http://backend:8000/ws`)
- Caching policies
- Security headers

### Network Configuration

Both containers communicate through a custom bridge network (`drone-network`), allowing the frontend to reach the backend using the service name `backend`.

## 🐛 Troubleshooting

### Backend Won't Start

1. Check if ChromaDB is initialized:
   ```bash
   ls -la data/chromadb/
   ```

2. Verify environment variables:
   ```bash
   docker-compose exec backend env | grep OPENAI
   ```

3. Check logs for errors:
   ```bash
   docker-compose logs backend
   ```

### Frontend Can't Connect to Backend

1. Verify backend is healthy:
   ```bash
   docker-compose ps
   curl http://localhost:8000/docs
   ```

2. Check nginx proxy configuration:
   ```bash
   docker-compose exec frontend cat /etc/nginx/conf.d/default.conf
   ```

3. Test API endpoint:
   ```bash
   curl http://localhost/api/health
   ```

### Port Already in Use

If ports 80 or 8000 are already in use, modify `docker-compose.yml`:

```yaml
services:
  backend:
    ports:
      - "8001:8000"  # Change host port
  
  frontend:
    ports:
      - "8080:80"    # Change host port
```

### Database Reset

To reset the ChromaDB database:

```bash
# Stop containers
docker-compose down

# Remove database files
rm -rf data/chromadb/*

# Reingest data
python rag/ingest_data.py

# Restart containers
docker-compose up -d
```

## 📊 Monitoring

### Health Checks

Both containers include health checks that can be monitored:

```bash
# Check health status
docker-compose ps

# Inspect backend health
docker inspect --format='{{.State.Health.Status}}' drone-intel-backend

# Inspect frontend health
docker inspect --format='{{.State.Health.Status}}' drone-intel-frontend
```

### Resource Usage

Monitor container resource consumption:

```bash
# Real-time stats
docker stats

# Specific containers
docker stats drone-intel-backend drone-intel-frontend
```

## 🚢 Production Deployment

### Using Docker Compose

For production deployments, consider:

1. **Use environment-specific compose files**:
   ```bash
   docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d
   ```

2. **Add resource limits** in `docker-compose.yml`:
   ```yaml
   services:
     backend:
       deploy:
         resources:
           limits:
             cpus: '2'
             memory: 4G
           reservations:
             cpus: '1'
             memory: 2G
   ```

3. **Enable SSL/TLS**:
   - Use a reverse proxy (Traefik, Nginx Proxy Manager)
   - Or add SSL configuration to nginx.conf

### Building Production Images

```bash
# Build optimized images
docker-compose build --no-cache

# Tag images for registry
docker tag drone-intelligence-system_backend:latest your-registry/drone-backend:v1.0
docker tag drone-intelligence-system_frontend:latest your-registry/drone-frontend:v1.0

# Push to registry
docker push your-registry/drone-backend:v1.0
docker push your-registry/drone-frontend:v1.0
```

## 🔐 Security Best Practices

1. **Never commit `.env` file** - Use `.env.example` as template
2. **Use secrets management** - Consider Docker Secrets or external vaults
3. **Limit container permissions** - Run containers as non-root users
4. **Regular updates** - Keep base images updated
5. **Scan images** - Use `docker scan` to detect vulnerabilities

```bash
# Scan images for vulnerabilities
docker scan drone-intelligence-system_backend
docker scan drone-intelligence-system_frontend
```

## 📈 Scaling

To run multiple backend instances:

```yaml
services:
  backend:
    deploy:
      replicas: 3
```

Or manually:
```bash
docker-compose up -d --scale backend=3
```

## 🧹 Cleanup

Remove all containers and volumes:

```bash
# Stop and remove containers
docker-compose down

# Remove volumes too
docker-compose down -v

# Remove images
docker-compose down --rmi all

# Complete cleanup
docker system prune -a --volumes
```

## 📝 Additional Notes

- **First-time setup**: Data ingestion must be completed before building containers
- **Data persistence**: ChromaDB and uploaded documents are persisted via volumes
- **Development**: For development, mount source code as volumes for hot-reloading
- **Logs**: All logs are output to stdout/stderr for Docker logging drivers

## 🆘 Support

If you encounter issues:

1. Check logs: `docker-compose logs -f`
2. Verify environment: `docker-compose config`
3. Test connectivity: `docker-compose exec backend curl http://localhost:8000/docs`
4. Rebuild: `docker-compose up -d --build --force-recreate`

---

**Version**: 1.0  
**Last Updated**: February 2026
