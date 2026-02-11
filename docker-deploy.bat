@echo off
REM Docker Deployment Helper Script for Drone Intelligence System (Windows)
REM This script provides convenient commands for managing Docker containers

setlocal enabledelayedexpansion

set PROJECT_NAME=drone-intelligence-system
set COMPOSE_FILE=docker-compose.yml

REM Main script logic
if "%1"=="" goto help
if "%1"=="deploy" goto deploy
if "%1"=="build" goto build
if "%1"=="start" goto start
if "%1"=="stop" goto stop
if "%1"=="restart" goto restart
if "%1"=="status" goto status
if "%1"=="logs" goto logs
if "%1"=="init-db" goto init_db
if "%1"=="cleanup" goto cleanup
if "%1"=="help" goto help
if "%1"=="-h" goto help
if "%1"=="--help" goto help

echo Unknown command: %1
echo.
goto help

:deploy
echo [INFO] Starting full deployment...
call :check_prerequisites
if errorlevel 1 exit /b 1
call :init_database
call :build
call :start
echo.
echo [SUCCESS] Deployment complete!
call :status
goto :eof

:check_prerequisites
echo [INFO] Checking prerequisites...

where docker >nul 2>nul
if errorlevel 1 (
    echo [ERROR] Docker is not installed. Please install Docker Desktop first.
    exit /b 1
)

where docker-compose >nul 2>nul
if errorlevel 1 (
    echo [ERROR] Docker Compose is not installed. Please install Docker Compose first.
    exit /b 1
)

if not exist ".env" (
    echo [WARNING] .env file not found. Creating from .env.example...
    copy .env.example .env >nul
    echo [INFO] Please edit .env and add your OPENAI_API_KEY
    exit /b 1
)

echo [SUCCESS] Prerequisites check passed
goto :eof

:init_database
echo [INFO] Checking ChromaDB vector database...

if not exist "data\chromadb" (
    echo [INFO] Running data ingestion...
    python rag\ingest_data.py
    echo [SUCCESS] Database initialized
) else (
    dir /b data\chromadb | findstr "^" >nul
    if errorlevel 1 (
        echo [INFO] Running data ingestion...
        python rag\ingest_data.py
        echo [SUCCESS] Database initialized
    ) else (
        echo [INFO] Database already exists
    )
)
goto :eof

:build
echo [INFO] Building Docker containers...
docker-compose build --no-cache
if errorlevel 1 (
    echo [ERROR] Build failed
    exit /b 1
)
echo [SUCCESS] Containers built successfully
goto :eof

:start
echo [INFO] Starting services...
docker-compose up -d
if errorlevel 1 (
    echo [ERROR] Failed to start services
    exit /b 1
)
echo [SUCCESS] Services started

echo [INFO] Waiting for services to be healthy...
timeout /t 5 /nobreak >nul

docker-compose ps
goto :eof

:stop
echo [INFO] Stopping services...
docker-compose down
echo [SUCCESS] Services stopped
goto :eof

:restart
echo [INFO] Restarting services...
docker-compose restart
echo [SUCCESS] Services restarted
goto :eof

:logs
if "%2"=="" (
    docker-compose logs -f
) else (
    docker-compose logs -f %2
)
goto :eof

:status
echo [INFO] Service status:
docker-compose ps
echo.

echo [INFO] Health checks:
docker inspect --format="Backend: {{.State.Health.Status}}" drone-intel-backend 2>nul || echo Backend: Not running
docker inspect --format="Frontend: {{.State.Health.Status}}" drone-intel-frontend 2>nul || echo Frontend: Not running
echo.

echo [INFO] Access URLs:
echo   Frontend: http://localhost
echo   Backend API: http://localhost:8000
echo   API Docs: http://localhost:8000/docs
goto :eof

:cleanup
echo [WARNING] This will remove all containers, networks, and optionally volumes.
set /p CONFIRM="Are you sure? (y/N): "
if /i not "%CONFIRM%"=="y" (
    echo [INFO] Cleanup cancelled
    goto :eof
)

echo [INFO] Cleaning up...
docker-compose down

set /p REMOVE_VOLUMES="Remove volumes (database and uploads)? (y/N): "
if /i "%REMOVE_VOLUMES%"=="y" (
    docker-compose down -v
    echo [SUCCESS] Containers, networks, and volumes removed
) else (
    echo [SUCCESS] Containers and networks removed (volumes preserved)
)
goto :eof

:help
echo Docker Deployment Helper for Drone Intelligence System (Windows)
echo.
echo Usage: docker-deploy.bat [command]
echo.
echo Commands:
echo   deploy      - Full deployment (check, init, build, start)
echo   build       - Build Docker images
echo   start       - Start services
echo   stop        - Stop services
echo   restart     - Restart services
echo   status      - Show service status and health
echo   logs [svc]  - View logs (optionally for specific service)
echo   init-db     - Initialize/reingest database
echo   cleanup     - Remove containers and optionally volumes
echo   help        - Show this help message
echo.
echo Examples:
echo   docker-deploy.bat deploy           # Full deployment
echo   docker-deploy.bat logs backend     # View backend logs
echo   docker-deploy.bat status           # Check status
goto :eof

