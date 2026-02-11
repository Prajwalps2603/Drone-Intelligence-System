# 🚁 Drone Intelligence System — India Knowledge Hub

<div align="center">

![Drone Intelligence](https://img.shields.io/badge/Drone-Intelligence-6366f1?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10-3776AB?style=for-the-badge&logo=python&logoColor=white)
![React](https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini_AI-2.0_Flash-4285F4?style=for-the-badge&logo=google&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_DB-FF6F00?style=for-the-badge)

**A full-stack AI-powered platform for drone regulations, analytics, ROI calculations, and intelligent insights — built specifically for the Indian drone ecosystem.**

</div>

---

## 📑 Table of Contents

- [Overview](#-overview)
- [Architecture Diagram](#-architecture-diagram)
- [System Workflow](#-system-workflow)
- [Tech Stack & Libraries](#-tech-stack--libraries)
- [Project Structure](#-project-structure)
- [Backend — FastAPI](#-backend--fastapi)
- [Frontend — React Dashboard](#-frontend--react-dashboard)
- [RAG Pipeline](#-rag-pipeline-retrieval-augmented-generation)
- [WebSocket — Real-Time Updates](#-websocket--real-time-updates)
- [MCP Server — Claude Desktop Integration](#-mcp-server--claude-desktop-integration)
- [Data Layer](#-data-layer)
- [API Endpoints Reference](#-api-endpoints-reference)
- [How Everything Connects](#-how-everything-connects)
- [Docker Deployment](#-docker-deployment)
- [Getting Started](#-getting-started)
- [Environment Variables](#-environment-variables)
- [Testing](#-testing)

---

## 🔭 Overview

**Drone Intelligence System** is a comprehensive full-stack application that serves as India's premier drone knowledge hub. It combines:

- **AI-Powered Chat** — Ask questions about Indian drone rules, use cases, and technical specs using a RAG (Retrieval-Augmented Generation) pipeline backed by Google Gemini AI and a ChromaDB vector database
- **Drone Database** — Browse and search a database of drones with technical specifications
- **Compliance Checker** — Verify if a drone flight is compliant with Indian DGCA regulations
- **Flight Time Calculator** — Estimate flight duration and range based on battery, weight, and weather
- **ROI Calculator** — Calculate return on investment for drone operations with break-even analysis
- **Real-Time Dashboard** — Live KPI updates via WebSocket (missions, active drones, compliance scores)
- **Document Upload** — Upload documents into the knowledge base for AI-powered retrieval
- **Analytics** — Track usage statistics, queries, and performance
- **MCP Server** — Expose drone tools to Claude Desktop via the Model Context Protocol

---

## 🏗 Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              USER / BROWSER                                 │
│                         (Chrome — http://localhost:3000)                    │
└──────────────────────┬──────────────────────┬───────────────────────────────┘
                       │  HTTP REST API        │  WebSocket (ws://localhost:8000/ws/kpi)
                       │  (JSON)               │  (Real-time JSON push)
                       ▼                       ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│                         REACT FRONTEND (Port 3000)                           │
│                                                                              │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐            │
│  │  Navbar   │ │ HomePage │ │ ChatPage │ │Calculators│ │Analytics │          │
│  │(Bell+Live)│ │(Dashboard│ │(AI Chat) │ │(ROI/     │ │(Charts + │           │
│  │Notifs)   │ │ +Footer) │ │          │ │ Flight)  │ │ Stats)   │            │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘ └──────────┘            │
│                                                                              │
│  ┌───────────────────────────────────────────────────────────────┐           │
│  │  Services Layer: profileService.js, useWebSocket.js hook      │           │
│  │  Context: ThemeContext (dark/light), ActivityContext          │           │
│  └───────────────────────────────────────────────────────────────┘           │
└──────────────────────┬──────────────────────┬───────────────────────────────┘
                       │                      │
                       ▼                      ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│                      FASTAPI BACKEND (Port 8000)                             │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────┐          │
│  │                      API Routes Layer                          │          │
│  │  /api/chat/*    → RAG Chat (Gemini AI + Vector DB)             │          │
│  │  /drones        → Drone Database (CSV)                         │          │
│  │  /regulations   → Regulations (CSV)                            │          │
│  │  /check/compliance → DGCA Compliance Checker                   │          │
│  │  /calculate/flight-time → Flight Time Calculator               │          │
│  │  /calculate/roi → ROI Calculator                               │          │
│  │  /api/upload/*  → Document Upload + Ingestion                  │          │
│  │  /api/analytics → Usage Analytics                              │          │
│  │  /api/profile   → User Profile                                 │          │
│  │  /api/dashboard → Dashboard Stats                              │          │
│  │  /ws/kpi        → WebSocket KPI Stream                         │          │
│  └────────────────────────────────────────────────────────────────┘          │
│                           │                                                  │
│                           ▼                                                  │
│  ┌────────────────────────────────────────────────────────────────┐          │
│  │                    RAG Pipeline                                │          │
│  │                                                                │          │
│  │  ┌─────────────┐    ┌──────────────┐    ┌───────────────┐      │          │
│  │  │ Query Input  │───▶│ Vector Search │───▶│ Context Build  │  │          │
│  │  └─────────────┘    │ (ChromaDB +   │    │ (Top 5 docs)   │    │          │
│  │                     │  MiniLM-L6-v2)│    └───────┬───────┘     │          │
│  │                     └──────────────┘            │              │          │
│  │                                                  ▼             │          │
│  │                                        ┌───────────────┐       │          │
│  │                                        │ Gemini 2.0    │       │          │
│  │                                        │ Flash (LLM)   │       │          │
│  │                                        └───────┬───────┘       │          │
│  │                                                │               │          │
│  │                                                ▼               │          │
│  │                                        ┌───────────────┐       │          │
│  │                                        │  AI Response   │      │          │
│  │                                        │  + Sources     │      │          │
│  │                                        └───────────────┘       │          │
│  └────────────────────────────────────────────────────────────────┘          │
│                           │                                                  │
│                           ▼                                                  │
│  ┌────────────────────────────────────────────────────────────────┐          │
│  │               DATA LAYER                                       │          │
│  │  ChromaDB (./data/chromadb)  — 74 vector-indexed documents     │          │
│  │  CSV Files (./data/processed) — drones, regulations, companies │          │
│  │  Raw Text (./data/raw) — drone rules, use cases, benefits      │          │
│  │  Synthetic (./data/synthetic) — flight data, business scenarios │         │
│  │  Uploads (./data/uploaded_documents) — user-uploaded docs       │         │
│  └────────────────────────────────────────────────────────────────┘          │
└──────────────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────────────────┐
│                    MCP SERVER (Separate Process — stdio)                     │
│                                                                              │
│  Model Context Protocol server for Claude Desktop integration                │
│  Tools: calculate_flight_time, calculate_roi, check_compliance,              │
│          select_drone                                                        │
└──────────────────────────────────────────────────────────────────────────────┘
```

---

## 🔄 System Workflow

### 1. Application Startup Flow

```
Server Start (uvicorn api.main:app)
        │
        ▼
  FastAPI app created
        │
        ▼
  CORS middleware configured (allow localhost:3000)
        │
        ▼
  @app.on_event("startup") triggers
        │
        ├──▶ VectorDatabaseService initialized
        │       └── ChromaDB PersistentClient created at ./data/chromadb
        │       └── Collection "drone_intelligence" loaded (74 documents)
        │
        ├──▶ RAGService initialized
        │       └── Gemini API key loaded from .env
        │       └── GenerativeModel("gemini-2.0-flash") created
        │
        └──▶ All 8 API routers registered
                └── chat, drones, regulations, compliance,
                    flight_time, roi, upload, analytics
```

### 2. AI Chat Workflow (RAG Pipeline)

```
User types question in Chat UI
        │
        ▼
  React ChatPage sends POST /api/chat/message { "message": "..." }
        │
        ▼
  FastAPI chat route calls rag_service.generate_response(query)
        │
        ▼
  ┌─ FAST PATH CHECK ─┐
  │ Is it a greeting?  │──yes──▶ Return instant response (no API call)
  │ Is it a help query?│──yes──▶ Return help text (no API call)
  └────────┬───────────┘
           │ no
           ▼
  STEP 1: Retrieve Context
  │   vector_db.query(query_text=query, n_results=5)
  │   ChromaDB uses sentence-transformers/all-MiniLM-L6-v2
  │   to embed the query → semantic similarity search
  │   Returns top 5 matching document chunks
  │
  STEP 2: Build Prompt
  │   Combine context documents + user question
  │   into a structured prompt with instructions
  │
  STEP 3: Generate with Gemini
  │   genai.GenerativeModel.generate_content(prompt)
  │   Temperature: 0.7, Max Tokens: 1500
  │
  STEP 4: Return Response
  │   { answer, sources[], context_used, model }
  │
  STEP 3 FALLBACK (if Gemini fails/quota exceeded):
  │   Return context-based answer extracted from
  │   the retrieved documents (no LLM needed)
  │
        ▼
  React displays answer with source citations
```

### 3. Real-Time KPI Flow (WebSocket)

```
React App mounts
        │
        ▼
  useWebSocket('ws://localhost:8000/ws/kpi') connects
        │
        ▼
  Backend WebSocket handler accepts connection
        │
        ▼
  Every 3-8 seconds, backend pushes:
  {
    "type": "kpi_update",
    "data": {
      "missions": 1249,
      "active_drones": 12,
      "compliance": 98,
      "alerts": [{ "type": "mission_start", "message": "..." }]
    }
  }
        │
        ▼
  Navbar.jsx receives wsData:
  ├── Updates profile dropdown stats (queries, calculations, reports)
  ├── Triggers update-flash animation
  └── Adds alerts to bell notification list (unread count badge)
```

### 4. Document Upload Flow

```
User selects file in Upload UI
        │
        ▼
  POST /api/upload/document (multipart/form-data)
        │
        ▼
  Backend validates file type (.pdf, .txt, .md, .csv)
        │
        ▼
  File saved to ./data/uploaded_documents/ with timestamp prefix
        │
        ▼
  Content extracted and chunked
        │
        ▼
  Chunks embedded via sentence-transformers (local)
        │
        ▼
  Embeddings + documents added to ChromaDB collection
        │
        ▼
  Document now searchable via AI Chat
```

---

## 🛠 Tech Stack & Libraries

### Backend (Python 3.10)

| Library | Version | Purpose |
|---------|---------|---------|
| **FastAPI** | 0.104.1 | High-performance async web framework for REST API + WebSocket |
| **Uvicorn** | 0.24.0 | ASGI server to run FastAPI |
| **Pydantic** | 2.5.0 | Data validation and serialization for request/response models |
| **ChromaDB** | 0.4.22 | Vector database for storing and querying document embeddings |
| **google-generativeai** | ≥0.8.0 | Google Gemini AI SDK for LLM-powered responses |
| **sentence-transformers** | 2.2.2 | Local embedding model (all-MiniLM-L6-v2) for vector search |
| **python-dotenv** | 1.0.0 | Load environment variables from `.env` file |
| **Pandas** | 2.1.4 | Data manipulation for CSV datasets |
| **pytest** | 7.4.3 | Testing framework |
| **httpx** | 0.25.2 | Async HTTP client for testing |

### Frontend (React 19)

| Library | Version | Purpose |
|---------|---------|---------|
| **React** | 19.2.4 | UI component library |
| **React DOM** | 19.2.4 | DOM rendering for React |
| **React Router DOM** | 6.22.0 | Client-side routing (SPA navigation) |
| **React Scripts** | 5.0.1 | Build tooling (Webpack, Babel, ESLint) |

### Infrastructure

| Tool | Purpose |
|------|---------|
| **Docker** | Containerization for backend & frontend |
| **Docker Compose** | Multi-container orchestration |
| **Nginx** | Reverse proxy for production frontend serving |
| **MCP (Model Context Protocol)** | Claude Desktop integration via stdio transport |

---

## 📂 Project Structure

```
drone-intelligence-system/
│
├── 📁 api/                          # FastAPI Backend
│   ├── __init__.py
│   ├── main.py                      # App entry point, startup, WebSocket, CORS
│   └── routes/
│       ├── analytics.py             # GET  /api/analytics — usage stats
│       ├── chat.py                  # POST /api/chat/message — AI chat (RAG)
│       │                            # GET  /api/chat/health — system health
│       │                            # POST /api/chat/ingest — manual ingestion
│       ├── compliance.py            # POST /check/compliance — DGCA compliance
│       ├── drones.py                # GET  /drones — drone database
│       ├── flight_time.py           # POST /calculate/flight-time
│       ├── regulations.py           # GET  /regulations — regulation database
│       ├── roi.py                   # POST /calculate/roi
│       └── upload.py                # POST /api/upload/document
│
├── 📁 rag/                          # RAG Pipeline
│   ├── ingest_data.py               # Data ingestion script (text → chunks → vectors)
│   ├── rag_service.py               # RAG orchestrator (retrieve → prompt → generate)
│   └── vector_database.py           # ChromaDB wrapper (add, query, manage)
│
├── 📁 data/                         # All Data
│   ├── chromadb/                    # ChromaDB persistent storage (74 documents)
│   │   └── chroma.sqlite3
│   ├── raw/                         # Source text files
│   │   ├── india_drone_rules.txt    # Indian DGCA drone regulations
│   │   ├── drone_use_cases.txt      # Use case descriptions
│   │   ├── drone_benefits.txt       # Benefits of drone technology
│   │   ├── drone_drawbacks.txt      # Limitations and challenges
│   │   └── drone_business_scope.txt # Business opportunities
│   ├── processed/                   # Cleaned CSV datasets
│   │   ├── drones.csv               # Drone specifications database
│   │   ├── regulations.csv          # Indian drone regulations
│   │   ├── companies.csv            # Indian drone companies
│   │   └── roi_scenarios.csv        # ROI scenario data
│   ├── synthetic/                   # Generated data
│   │   ├── flight_data.csv          # Simulated flight records
│   │   └── business_scenarios.csv   # Business scenario data
│   └── uploaded_documents/          # User-uploaded files
│
├── 📁 drone-intel-dashboard/        # React Frontend
│   ├── public/
│   │   ├── index.html               # Entry HTML (title: Drone Intelligence)
│   │   ├── drone-favicon.svg         # Custom drone icon
│   │   └── manifest.json
│   └── src/
│       ├── App.js                   # Root component (Router, Navbar, Pages)
│       ├── components/
│       │   ├── Navbar/              # Top nav bar (bell notifications, profile)
│       │   ├── Footer/              # Page footer (Home page only)
│       │   ├── ChatAssistant/       # AI Chat interface components
│       │   ├── Dashboard/           # Dashboard widgets
│       │   ├── DashboardHome/       # Home page specific components
│       │   ├── Analytics/           # Charts and analytics views
│       │   ├── Calculators/         # ROI & Flight Time calculator UIs
│       │   ├── DroneDatabase/       # Drone listing and search
│       │   ├── Regulations/         # Regulation browser
│       │   └── common/              # Shared: Icons, GlassCard, StatCard, etc.
│       ├── pages/                   # Page-level components
│       │   ├── HomePage.jsx         # Dashboard + Footer
│       │   ├── ChatPage.jsx         # AI Chat interface
│       │   ├── CalculatorsPage.jsx  # ROI + Flight Time tabs
│       │   ├── RegulationsPage.jsx  # Regulation browser + compliance
│       │   ├── DatabasePage.jsx     # Drone database browser
│       │   └── AnalyticsPage.jsx    # Usage analytics
│       ├── context/                 # ThemeContext, ActivityContext
│       ├── hooks/                   # useWebSocket (auto-reconnect)
│       ├── services/                # profileService (offline-first API calls)
│       └── styles/                  # Global CSS variables, glass effects
│
├── 📁 mcp_server/                   # MCP Server for Claude Desktop
│   ├── server.py                    # MCP tool definitions
│   ├── claude_desktop_config.json
│   └── tools/                       # flight_calculator, roi_calculator,
│                                    # compliance_checker, drone_selector
│
├── 📁 tests/                        # Backend test suite (8 test files)
│
├── .env                             # Environment variables (Gemini key, paths)
├── requirements.txt                 # Python dependencies
├── docker-compose.yml               # Docker orchestration (2 services)
├── Dockerfile.backend               # Backend container (Python 3.10)
├── Dockerfile.frontend              # Frontend container (Nginx)
└── nginx.conf                       # Nginx reverse proxy config
```

---

## ⚙ Backend — FastAPI

### Entry Point: `api/main.py`

The FastAPI app is the central hub:

1. **Startup Event** — On boot, initializes the RAG system:
   - Creates a `VectorDatabaseService` (ChromaDB persistent client at `./data/chromadb`)
   - Loads the `drone_intelligence` collection with 74 pre-indexed document chunks
   - Creates a `RAGService` with Gemini 2.0 Flash model configured via `.env`

2. **CORS Middleware** — Allows `localhost:3000` (React dev server) to communicate with the backend

3. **8 Route Modules** — Each imported and registered as API routers:

   | Router | Prefix | Purpose |
   |--------|--------|---------|
   | `chat_router` | `/api/chat` | AI-powered Q&A via RAG pipeline |
   | `drone_router` | `/drones` | Serve drone specs from CSV |
   | `regulation_router` | `/regulations` | Serve Indian regulations from CSV |
   | `compliance_router` | `/check` | DGCA compliance validation |
   | `flight_router` | `/calculate` | Flight time estimation |
   | `roi_router` | `/calculate` | ROI calculation |
   | `upload_router` | `/api/upload` | Document upload + vector DB ingestion |
   | `analytics_router` | `/api/analytics` | Usage tracking and stats |

4. **WebSocket Manager** — Manages real-time connections, broadcasts KPI updates every 3-8 seconds with simulated drone mission data, active drone counts, and system alerts

---

## 💎 Frontend — React Dashboard

### Key Architecture Decisions

- **React 19** with functional components and hooks throughout
- **React Router v6** for SPA client-side navigation across 6 pages
- **No UI framework** — Fully custom CSS with glass morphism design system
- **Custom Icons** — 30+ hand-crafted SVG icons in `Icons.jsx` (zero icon library dependency)
- **Dark/Light Theme** — React Context with `data-theme` CSS attribute and localStorage persistence

### Pages

| Page | Route | Features |
|------|-------|----------|
| **Home** | `/` | Live KPI dashboard, stat cards, quick actions, footer with system status |
| **AI Chat** | `/chat` | Real-time AI chat with source citations and typing indicators |
| **Calculators** | `/calculators` | ROI calculator + Flight Time calculator (tabbed) |
| **Regulations** | `/regulations` | Searchable regulation database + compliance checker |
| **Database** | `/database` | Drone specs browser with filters and search |
| **Analytics** | `/analytics` | Usage stats, query trends, performance charts |

### Navbar Features

- **Navigation** — 6 nav items with active state indicators and icon labels
- **Bell Notifications** — Live alerts from WebSocket appear as unread notifications with counter badge
- **Profile Dropdown** — User info, live stats with LIVE/Cached indicator, theme toggle, sign out
- **Glass Morphism** — Blurred glass-effect styling throughout

### Services & Hooks

- **`useWebSocket(url)`** — Custom hook providing:
  - Automatic reconnection with exponential backoff (up to 10 attempts, max 30s delay)
  - Returns: `{ data, isConnected, error, sendMessage, reconnect }`
  - Graceful degradation when backend is unavailable

- **`profileService.js`** — Offline-first data fetching pattern:
  - 3-second timeout via `AbortController`
  - Falls back to localStorage cache on failure
  - Falls back to hardcoded defaults as last resort

---

## 🧠 RAG Pipeline (Retrieval-Augmented Generation)

The RAG pipeline is the core AI feature, connecting the vector database to Gemini AI:

### Components

```
┌──────────────┐     ┌──────────────────┐     ┌──────────────┐
│  Knowledge   │     │   ChromaDB       │     │  Gemini AI   │
│  Base (Text) │────▶│   Vector Store  │────▶│  2.0 Flash   │
│  74 docs     │     │  (MiniLM-L6-v2)  │     │  (Google)    │
└──────────────┘     └──────────────────┘     └──────────────┘
```

### How It Works

1. **Data Ingestion** (`rag/ingest_data.py`):
   - Reads raw text files from `data/raw/` (drone rules, use cases, benefits, drawbacks, business scope)
   - **Chunking**: Splits each document into overlapping chunks (600-1000 chars with 100-200 char overlap) to preserve context at boundaries
   - **Embedding**: Uses `sentence-transformers/all-MiniLM-L6-v2` (runs locally, no API needed) to convert text into 384-dimensional vectors
   - **Storage**: Inserts chunks + embeddings + metadata into ChromaDB collection `drone_intelligence`
   - Processes in batches of 10 to prevent memory issues

2. **Query Processing** (`rag/rag_service.py`):
   - Embeds the user's query using the same MiniLM-L6-v2 model (consistent embedding space)
   - Performs semantic similarity search in ChromaDB → returns top 5 most relevant chunks
   - Builds a structured prompt combining: context documents + instructions + user question
   - Sends to Gemini 2.0 Flash for generation (temperature=0.7, max_tokens=1500)
   - Returns answer + source citations with category and document metadata

3. **Fallback Chain** (ensures the system always responds):
   - If query is a greeting ("hi", "hello") → instant reply, no API call
   - If query is a help request → instant help text, no API call
   - If Gemini quota exceeded (HTTP 429) → extract and summarize from the retrieved context documents
   - If no relevant context found → honest "I couldn't find relevant information" response

### Vector Database (`rag/vector_database.py`)

- **Engine**: ChromaDB `PersistentClient` (SQLite-backed at `./data/chromadb/`)
- **Collection**: `drone_intelligence` with 74 indexed document chunks
- **Embedding Model**: `all-MiniLM-L6-v2` — runs 100% locally (384-dim vectors, ~80MB model)
- **Operations**: `add_documents()` (batch insert with embeddings), `query()` (text or embedding search), `count()`

---

## 🔌 WebSocket — Real-Time Updates

### Connection Flow

```
Frontend                              Backend
   │                                     │
   │──── WS Connect ────────────────────▶│
   │     ws://localhost:8000/ws/kpi      │
   │                                     │
   │◀──── Accept ───────────────────────│
   │                                     │
   │◀──── KPI Update (every 3-8s) ──────│
   │  { type: "kpi_update",              │
   │    data: { missions, drones,        │
   │            alerts[], ... } }        │
   │                                     │
   │◀──── KPI Update ───────────────────│
   │         ... continues ...           │
```

### Data Fields Pushed

| Field | Type | Description |
|-------|------|-------------|
| `missions` | int | Total mission count (increments over time) |
| `drones` | int | Total registered drones |
| `active_drones` | int | Currently active drones (8-15 range) |
| `compliance` | int | Compliance score percentage (95-100%) |
| `missions_today` | int | Missions started today |
| `queries` | int | Total AI queries processed |
| `calculations` | int | Calculator uses |
| `reports` | int | Reports generated |
| `alerts[]` | array | Latest 5 alerts (mission starts, drone status, weather, system) |

### Frontend Handling

- **Navbar stats** — Profile dropdown shows live queries/calculations/reports counters
- **Bell icon** — Receives WebSocket alerts as unread notifications with animated counter badge
- **Flash animation** — Stats flash briefly on each live update
- **LIVE/Cached indicator** — Shows connection status (green "LIVE" or gray "Cached")
- **Reconnection** — Exponential backoff from 1s → 2s → 4s → ... → 30s max, up to 10 attempts

---

## 🤖 MCP Server — Claude Desktop Integration

The MCP (Model Context Protocol) server allows Claude Desktop to use drone intelligence tools directly in conversation.

### Available Tools

| Tool | Parameters | Returns |
|------|-----------|---------|
| `calculate_flight_time` | battery_capacity, drone_weight, payload_weight, weather | flight_time_minutes, range_km, recommendations |
| `calculate_roi` | initial_investment, monthly_cost, monthly_revenue | roi_percent, break_even_months, yearly_profit |
| `check_compliance` | drone_weight, purpose, location | is_compliant, permits_required[], violations[] |
| `select_drone` | use_case, budget, requirements | recommended_drones[] with specs |

### Setup

Add to `~/Library/Application Support/Claude/claude_desktop_config.json` (macOS) or equivalent:

```json
{
  "mcpServers": {
    "drone-intelligence": {
      "command": "python",
      "args": ["mcp_server/server.py"],
      "cwd": "/path/to/drone-intelligence-system"
    }
  }
}
```

---

## 💾 Data Layer

### Data Sources

| Directory | Files | Purpose |
|-----------|-------|---------|
| `data/raw/` | 5 text files | Source knowledge — Indian drone rules, use cases, benefits, drawbacks, business scope |
| `data/processed/` | 4 CSV files | Cleaned datasets — drones, regulations, companies, ROI scenarios |
| `data/synthetic/` | 2 CSV files | Generated data — flight records, business scenarios |
| `data/chromadb/` | SQLite DB | Vector database with 74 embedded document chunks |
| `data/uploaded_documents/` | User files | Documents uploaded via the UI for RAG ingestion |

### Data Flow Diagram

```
Raw Text Files ──▶ ingest_data.py ──▶ chunk_text() ──▶ embed (MiniLM) ──▶ ChromaDB
                                                                              │
CSV Files ──────────────────────▶ pandas.read_csv() ──▶ API JSON Response     │
                                                                              │
User Uploads ──▶ upload route ──▶ save to disk ──▶ chunk + embed ────────────▶│
                                                                              │
AI Chat Query ──▶ embed query ──▶ similarity search ◀─────────────────────────┘
                                        │
                                        ▼
                                  Top 5 results → Gemini prompt → AI Answer
```

---

## 📡 API Endpoints Reference

### Chat & AI

| Method | Endpoint | Body | Description |
|--------|----------|------|-------------|
| `POST` | `/api/chat/message` | `{ "message": "string" }` | Send a message to the AI chatbot |
| `GET` | `/api/chat/health` | — | Check RAG system health (DB docs, Gemini status) |
| `POST` | `/api/chat/ingest` | — | Trigger manual data ingestion |

### Calculators

| Method | Endpoint | Body | Description |
|--------|----------|------|-------------|
| `POST` | `/calculate/flight-time` | `{ battery_capacity, drone_weight, payload_weight, weather }` | Estimate flight duration and range |
| `POST` | `/calculate/roi` | `{ initial_investment, monthly_cost, monthly_revenue }` | Calculate ROI, profit, break-even |

### Data

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/drones` | List all drones from CSV database |
| `GET` | `/regulations` | List all Indian drone regulations |
| `POST` | `/check/compliance` | Check DGCA flight compliance |

### System

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | API running status message |
| `GET` | `/health` | Health check with timestamp |
| `GET` | `/api/profile` | User profile data |
| `GET` | `/api/dashboard` | Dashboard statistics |
| `GET` | `/api/analytics` | Usage analytics |
| `POST` | `/api/upload/document` | Upload document to knowledge base |
| `WS` | `/ws/kpi` | WebSocket for live KPI stream |

---

## 🔗 How Everything Connects

### Connection Map

```
                    ┌─────────────┐
                    │   .env File  │
                    │  GEMINI_KEY  │
                    │  CHROMA_PATH │
                    └──────┬──────┘
                           │ loaded by python-dotenv
                           ▼
┌─────────┐  HTTP   ┌──────────────┐  imports   ┌──────────────┐
│  React   │◀──────▶│   FastAPI     │──────────▶│  RAG Service  │
│ :3000   │  CORS   │   :8000      │            │              │
└─────────┘         └──────────────┘            └──────┬───────┘
     │                    │                            │
     │ WebSocket          │ serves CSV                 │ queries
     │                    │ via pandas                 ▼
     │              ┌─────┴──────┐            ┌──────────────┐
     └─────────────▶│  WebSocket │            │   ChromaDB   │
                    │  Manager   │            │  + MiniLM     │
                    └────────────┘            │  Embeddings   │
                                              └──────────────┘
                                                     │
                                              ┌──────┴───────┐
                                              │  Gemini AI   │
                                              │  (Google API) │
                                              └──────────────┘
```

### Key Integration Points Explained

| # | Connection | How It Works |
|---|-----------|--------------|
| 1 | **Frontend ↔ Backend (REST)** | React uses `fetch()` to call `http://localhost:8000/*` endpoints. FastAPI CORS middleware allows the cross-origin requests from port 3000. |
| 2 | **Frontend ↔ Backend (WebSocket)** | `useWebSocket` hook opens a persistent connection to `ws://localhost:8000/ws/kpi`. Backend's `ConnectionManager` accepts the socket and pushes JSON KPI data every 3-8 seconds. |
| 3 | **Backend ↔ ChromaDB** | `VectorDatabaseService` creates a ChromaDB `PersistentClient` with SQLite storage. Uses `sentence-transformers/all-MiniLM-L6-v2` to generate 384-dim embeddings for both documents (at ingestion) and queries (at search time). |
| 4 | **Backend ↔ Gemini AI** | `RAGService` calls `google.generativeai.configure(api_key=...)` with the key from `.env`, creates `GenerativeModel("gemini-2.0-flash")`, and invokes `model.generate_content(prompt)` with temperature and token limits. |
| 5 | **Data Ingestion** | `ingest_data.py` reads 5 raw text files → chunks each with overlap → generates local embeddings → stores in ChromaDB. Run once to populate 74 document chunks. |
| 6 | **Document Upload** | React upload form → `POST /api/upload/document` → FastAPI saves file to disk → reads content → chunks → embeds locally → inserts into ChromaDB → immediately searchable via AI Chat. |
| 7 | **MCP ↔ Claude Desktop** | Separate Python process (`mcp_server/server.py`) communicates via stdio using Model Context Protocol. Exposes 4 callable tools that Claude can invoke during conversation. |
| 8 | **Theme Persistence** | `ThemeContext` stores `isDark` in localStorage, applies `data-theme="dark"` on `<html>`. All CSS uses CSS custom properties that switch based on this attribute. |
| 9 | **Notifications Flow** | WebSocket pushes `alerts[]` → Navbar's `useEffect` detects new alerts → adds to `notifications` state (with dedup) → unread counter updates → bell badge animates → saved to localStorage. |

---

## 🐳 Docker Deployment

### Architecture

```
┌─────────────────────────────────────────────┐
│              Docker Network                 │
│              (drone-network)                │
│                                             │
│  ┌──────────────┐     ┌──────────────┐      │
│  │   Backend     │     │   Frontend   │     │
│  │  Python 3.10  │     │   Nginx      │     │
│  │  Port 8000    │◀───│   Port 80    │      │
│  │               │     │              │     │
│  │  Volumes:     │     │  Serves      │     │
│  │  - chromadb   │     │  React build │     │
│  │  - uploads    │     │              │     │
│  └──────────────┘     └──────────────┘      │
└─────────────────────────────────────────────┘
```

### Quick Deploy

```bash
# Build and run both containers
docker-compose up --build -d

# Frontend: http://localhost (port 80)
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs

# Stop
docker-compose down
```

### Volumes

| Volume | Container Path | Purpose |
|--------|---------------|---------|
| `chromadb-data` | `/app/data/chromadb` | Persist vector database across restarts |
| `uploaded-documents` | `/app/data/uploaded_documents` | Persist user-uploaded files |

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.10+**
- **Node.js 18+** and npm
- **Google Gemini API Key** — Free tier available at [Google AI Studio](https://aistudio.google.com/)

### 1. Setup Backend

```bash
cd drone-intelligence-system

# Create virtual environment
python -m venv venv

# Activate (Windows PowerShell)
venv\Scripts\Activate.ps1
# Activate (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Environment

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-2.0-flash
CHROMA_DB_PATH=./data/chromadb
TEMPERATURE=0.7
MAX_TOKENS=1500
```

### 3. Ingest Data (First Time Only)

```bash
python rag/ingest_data.py
```

This chunks all raw text files and stores 74 embedded documents in ChromaDB.

### 4. Start Backend Server

```bash
python -m uvicorn api.main:app --reload --port 8000
```

Verify at http://localhost:8000/health → `{"status": "healthy"}`

### 5. Start Frontend

```bash
cd drone-intel-dashboard
npm install
npm start
```

Opens automatically at http://localhost:3000

---

## 🔐 Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `GEMINI_API_KEY` | Yes | — | Google Gemini API key for AI responses |
| `GEMINI_MODEL` | No | `gemini-2.0-flash` | Gemini model name |
| `CHROMA_DB_PATH` | No | `./data/chromadb` | Path to ChromaDB persistent storage |
| `TEMPERATURE` | No | `0.7` | LLM generation creativity (0.0 = deterministic, 1.0 = creative) |
| `MAX_TOKENS` | No | `1500` | Maximum tokens in LLM response |

---

## 🧪 Testing

### Run All Backend Tests

```bash
cd drone-intelligence-system
pytest tests/ -v --cov=api
```

### Test Coverage

| Test File | Module | What It Tests |
|-----------|--------|--------------|
| `test_api_main.py` | `api/main.py` | Root endpoint, health check |
| `test_chat_api.py` | `api/routes/chat.py` | Chat message, health, ingestion |
| `test_compliance_api.py` | `api/routes/compliance.py` | DGCA compliance validation |
| `test_drones_api.py` | `api/routes/drones.py` | Drone database listing |
| `test_flight_time_api.py` | `api/routes/flight_time.py` | Flight time calculation |
| `test_regulations_api.py` | `api/routes/regulations.py` | Regulation listing |
| `test_roi_api.py` | `api/routes/roi.py` | ROI calculation |
| `test_upload_api.py` | `api/routes/upload.py` | Document upload |

### Quick API Test

```bash
# Test health
curl http://localhost:8000/api/chat/health

# Test AI chat
curl -X POST http://localhost:8000/api/chat/message \
  -H "Content-Type: application/json" \
  -d '{"message": "What are the drone regulations in India?"}'

# Test compliance
curl -X POST http://localhost:8000/check/compliance \
  -H "Content-Type: application/json" \
  -d '{"drone_weight": 2.5, "purpose": "commercial", "location": "Mumbai"}'

# Test flight time
curl -X POST http://localhost:8000/calculate/flight-time \
  -H "Content-Type: application/json" \
  -d '{"battery_capacity": 5000, "drone_weight": 2.0, "payload_weight": 0.5, "weather": "calm"}'
```

---

## 🧭 Instruction to Run the Project

This section explains how to run the project using:

✅ VS Code (Manual Setup – Backend + Frontend)

✅ Docker (Full Containerized Setup)

### ▶️ Run Using VS Code (Without Docker)

#### 🔹 Step 1: Start Backend

Open VS Code Terminal inside the root project folder:

```bash
cd drone-intelligence-system
..\venv\Scripts\python.exe -m uvicorn api.main:app --reload --port 8000
```

Backend will run at:

```
http://localhost:8000
```

API Docs available at:

```
http://localhost:8000/docs
```

#### 🔹 Step 2: Start Frontend (New Terminal)

Open a new terminal in VS Code:

```bash
cd drone-intelligence-system
cd drone-intel-dashboard
npm install
npm start
```

Frontend will run at:

```
http://localhost:3000
```

### 🐳 Run Using Docker (Recommended for Full Deployment)

Make sure Docker Desktop is running.

#### 🔹 Build and Start Containers

```bash
cd drone-intelligence-system
docker compose up --build
```

This will:

- Build Backend container
- Build Frontend container
- Start both services together

#### 🔹 If You Changed Code and Need Rebuild

Stop containers:

```bash
docker compose down
```

Rebuild images:

```bash
docker compose build
```

Start again:

```bash
docker compose up
```

### 📌 Notes

- Ensure `.env` file is properly configured before running.
- Backend runs on **Port 8000**
- Frontend runs on **Port 3000** (VS Code) or **Port 80** (Docker with Nginx)
- Docker volumes persist:
  - ChromaDB data
  - Uploaded documents

---

<div align="center">

**Built with ❤️ for the Indian Drone Ecosystem**

*Drone Intelligence System — Powering Smart Decisions in Indian Skies*

© 2026 Drone Intelligence India

</div>
