# 🌐 Golden Star Travel Network — B2B2C Multi-Tenant Travel & Financial Platform

[![Developer](https://img.shields.io/badge/Developer-Muhammad%20Danish-blue?style=for-the-badge&logo=github)](https://github.com/danishmalik7570-a11y)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)](https://python.org)
[![Django](https://img.shields.io/badge/Django-5.0%2B-092E20?style=for-the-badge&logo=django)](https://djangoproject.com)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-14%2B-336791?style=for-the-badge&logo=postgresql)](https://postgresql.org)
[![pgvector](https://img.shields.io/badge/pgvector-Supported-blueviolet?style=for-the-badge)](https://github.com/pgvector/pgvector)
[![Redis](https://img.shields.io/badge/Redis-7%2B-DC382D?style=for-the-badge&logo=redis)](https://redis.io)
[![Celery](https://img.shields.io/badge/Celery-5%2B-37814A?style=for-the-badge&logo=celery)](https://docs.celeryq.dev)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker)](https://docker.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

---

## 📌 Executive Summary

**Golden Star Travel Network** is an enterprise-grade, multi-tenant B2B2C travel management platform, financial ledger system, and AI-powered travel consultation engine designed and developed by **Muhammad Danish**. 

The platform bridges the gap between B2C travelers, B2B wholesale partner agencies, and central travel administration. Engineered with a decoupled microservice-ready architecture, it combines **Django 5** for core administrative workflows, **FastAPI** for high-concurrency async operations, **LangChain + pgvector** for AI retrieval-augmented generation (RAG), and a high-performance **NumPy/Pandas** analytical engine for ledger analytics and custom agency billing.

---

## 🌟 Key System Capabilities

### 👑 1. 3-Tier Role-Based Workspaces (RBAC)
- **Executive Super Admin Workspace:** Single-page dashboard (SPA) for real-time monitoring of agency finances, commission structures, visa application workflows, flight quotations, supplier ledgers, custom bills (`BILL-YYYY-XXXX`), and multi-format exports (PDF, Excel, Word, CSV).
- **B2B Partner Agent Workspace:** Wholesale agent portal providing real-time credit metrics, wallet ledger summaries, sub-booking management, agency margin controls, and printable official approval vouchers.
- **B2C Customer Client Portal:** Seamless passenger interface to explore Umrah/Hajj itineraries, track visa approval lifecycles, search flight ticket offers, and interact with the AI Travel Counselor.

### 💰 2. Double-Entry Financial Engine & Wallet Ledgers
- **Agent Financial Ledger (`AgentLedger`):** Multi-type transaction engine (`credit` / `debit`) supporting categorizations for commissions, wallet top-ups, refunds, and adjustments.
- **Custom Agency Billing (`AdminCustomBill`):** Departmental bill creation (`umrah`, `hajj`, `visa`, `ticket`, `general`) with automated balance tracking and vendor settlement management.
- **NumPy & Pandas Analytics:** In-memory high-speed analytical data pipeline powering revenue distribution charts, monthly performance metrics, and financial status reports.

### 🤖 3. Vector-Search AI Travel Counselor (RAG)
- **Semantic Inventory Retrieval:** Built using **LangChain** and local sentence transformer models (`all-MiniLM-L6-v2`) generating 384-dimensional vector embeddings of packages and tour itineraries.
- **pgvector Integration:** Utilizes PostgreSQL's `<->` cosine distance operator for instant vector similarity querying.
- **Graceful Fallback Mechanism:** Features an automatic in-memory **NumPy Cosine Similarity Engine** that executes seamlessly if `pgvector` is uninitialized on the host database.

### ⚡ 4. High-Performance Asynchronous Architecture
- **Sub-10ms Non-Blocking Authentication:** Multi-threaded email daemon (`threading.Thread`) offloading SMTP transport, preventing thread starvation during user registration and OTP verification.
- **OTP Expiration Lifecycle:** Strict 300-second (5-minute) TTL enforcement on verification tokens with secure auto-regeneration.
- **Shared DB Schema:** Django ORM and FastAPI SQLAlchemy async sessions operate on the same relational database instance with active pre-ping connection pooling (`pool_size=10`, `max_overflow=20`).

### 📄 5. Modern Printable Business Documents
- **Official Visa Approval Letters:** Pixel-perfect printable document templates rendered in SVG/CSS layout with QR code validation, official seals, and security headers.
- **Executive System Reports:** Multi-section printable analytics reports formatted for A4 printing and automated PDF compilation.

---

## 🏗️ Master System Architecture

```mermaid
graph TD
    %% Users & Clients
    subgraph Client_Layer ["1. Client Access Tier"]
        Admin["👨‍💼 Super Admin Executive"]
        Agent["🤝 B2B Partner Agent"]
        Customer["✈️ B2C Traveler"]
    end

    %% Security & Routing
    subgraph Auth_Security ["2. Gateway & RBAC Security"]
        Gateway["🛡️ Nginx Reverse Proxy"]
        AuthDjango["🔐 Django RBAC Auth (@is_admin / @is_agent)"]
        FastAPIAuth["⚡ FastAPI Async Token Validator"]
    end

    %% Application Engines
    subgraph Application_Tier ["3. Application & Microservices Tier"]
        DjangoApp["🏛️ Django Core Admin :8000\n(CMS, RBAC, Wallets, Billing)"]
        FastAPIApp["⚡ FastAPI Async Engine :8001\n(High-Freq APIs, Booking Routers)"]
        LangChainApp["🤖 AI Chatbot Engine\n(LangChain + Embeddings)"]
        CeleryWorker["⚙️ Celery Task Worker\n(Async Email, Invoice Generation)"]
    end

    %% Storage & Caching
    subgraph Data_Tier ["4. Database & Memory Tier"]
        DB[(💾 PostgreSQL + pgvector\nShared Master DB Schema)]
        Redis[(⚡ Redis Cache & Task Broker)]
        MediaVault[(📁 Encrypted Media Vault\nPassport / CNIC Storage)]
    end

    %% Integrations & Automations
    subgraph Integration_Tier ["5. Workflow Automations & External APIs"]
        n8n["🔄 n8n Workflow Automation"]
        WhatsApp["💬 WhatsApp Business API"]
        GDS["✈️ GDS / Airline Ticketing APIs"]
    end

    %% Connections
    Admin --> Gateway
    Agent --> Gateway
    Customer --> Gateway

    Gateway --> AuthDjango
    Gateway --> FastAPIAuth

    AuthDjango --> DjangoApp
    FastAPIAuth --> FastAPIApp
    FastAPIApp --> LangChainApp

    DjangoApp --> CeleryWorker
    DjangoApp --> DB
    FastAPIApp --> DB
    LangChainApp --> DB
    CeleryWorker --> Redis

    DjangoApp --> n8n
    n8n --> WhatsApp
    n8n --> GDS
```

---

## 💾 Database Schema & Entity Relationship Diagram (ERD)

```mermaid
erDiagram
    User ||--o{ AgentLedger : "maintains ledger"
    User ||--o{ Booking : "places orders"
    User ||--o{ VisaApplication : "submits applications"
    User ||--o{ FlightQuoteRequest : "requests quotes"
    Package ||--o{ Booking : "booked in"

    User {
        int id PK
        string username UK
        string email UK
        string role "super_admin | agent | customer"
        string approval_status "pending | approved | rejected"
        boolean is_email_verified
        string email_verification_code
        datetime otp_created_at
    }

    AgentLedger {
        int id PK
        int agent_id FK
        string entry_type "credit | debit"
        string category "commission | payment | refund | adjustment"
        decimal amount
        string reference
        datetime created_at
    }

    AdminCustomBill {
        int id PK
        string bill_number UK "BILL-YYYY-XXXX"
        string title
        string department "umrah | hajj | visa | ticket | general"
        string bill_type "income | expense"
        string vendor_client_name
        decimal amount
        boolean is_paid
        datetime created_at
    }

    Package {
        int id PK
        string title
        string package_type "hajj | umrah | tour"
        decimal base_price
        int duration_days
        vector embedding "384-dim pgvector"
        boolean is_active
    }

    Booking {
        int id PK
        int user_id FK
        int package_id FK
        string booking_reference UK
        string sharing_category "quad | triple | double"
        decimal total_price
        string status "pending | confirmed | cancelled"
        datetime created_at
    }

    VisaApplication {
        int id PK
        int user_id FK
        string full_name
        string passport_number
        string country
        string status "pending | processing | approved | rejected"
        datetime created_at
    }

    FlightTicketOffer {
        int id PK
        string airline_name
        string flight_number
        string departure_city
        string destination_city
        decimal price
        int available_seats
    }
```

---

## 📂 Subsystem & Directory Layout

```
travel-agency-main/
│
├── PROJECT_ARCHITECTURE.md              # Detailed architecture specifications
├── PROJECT_DOCUMENTATION.md             # Full system manual & workflow breakdown
├── ADMIN_PANEL_DOCUMENTATION.md         # Single Page App admin panel architecture
├── TECH_STACK.md                        # Framework & library specifications
├── README.md                            # Main GitHub repository README
├── docker-compose.yml                   # Container orchestration deployment file
├── requirements.txt                     # Backend python dependencies
├── requirements-ai.txt                  # LangChain & vector library dependencies
│
├── core_admin/                          # 🏛️ Django Core Application Backend
│   ├── manage.py                        # Django administrative CLI
│   ├── config/                          # Project settings, routing, WSGI/ASGI
│   │   ├── settings.py                  # Environment config, DB, Redis, Celery setup
│   │   ├── urls.py                      # Core URL dispatcher
│   │   └── celery.py                    # Distributed task queue definition
│   │
│   ├── apps/                            # Modular Domain Applications
│   │   ├── accounts/                    # Custom User Model, RBAC, Agent Ledger & Financial APIs
│   │   ├── airline_ticketing/           # Ticketing engine & seat availability
│   │   ├── blog/                        # CMS articles, categorizations & RSS
│   │   ├── bookings/                    # Package checkout engine & reservation tracking
│   │   ├── common/                      # Shared helpers, decorators & utilities
│   │   ├── companies/                   # B2B Tenant profiles & credit management
│   │   ├── content/                     # Dynamic homepage layout, testimonials & sliders
│   │   ├── customers/                   # Traveler documents, passport vault & profile metadata
│   │   ├── flights/                     # Flight quotes & airline offer catalog
│   │   ├── notifications/               # Automated email, browser & webhook dispatches
│   │   ├── packages/                    # Hajj, Umrah & holiday package management
│   │   ├── payments/                    # B2B wallet, gateway integrations & billing
│   │   └── visa/                        # Visa application desk & printable letter generator
│   │
│   └── templates/                       # Frontend HTML Template Ecosystem
│       ├── base.html                    # Master layout wrapper
│       ├── dashboard/                   # 3-Tier Workspaces (Admin SPA, Agent, Customer)
│       ├── letters/                     # SVG/CSS Printable Approval Letters
│       └── reports/                     # Executive Financial Reports
│
├── fast_api/                            # ⚡ FastAPI High-Performance Async Service
│   ├── main.py                          # FastAPI instance & router bindings
│   ├── database.py                      # SQLAlchemy async connection pooling
│   └── routers/                         # Asynchronous Endpoint Controllers
│       ├── bookings.py                  # High-speed checkout & cart reservations
│       ├── chatbot.py                   # Vector RAG AI Chatbot endpoint
│       ├── flights.py                   # Live flight availability search
│       ├── packages.py                  # Async package catalog filtering
│       ├── payments.py                  # Wallet balance verification APIs
│       └── visa.py                      # Instant visa status verification
│
├── ai_chatbot/                          # 🤖 RAG Vector Engine
│   ├── chain.py                         # LangChain prompt execution logic
│   ├── embeddings.py                    # Local SentenceTransformer embedding generator
│   └── retriever.py                     # PostgreSQL pgvector + NumPy fallback engine
│
├── automation/                          # 🔄 Workflow Automation Hooks
│   └── n8n_workflows/                   # Webhook integration definitions & triggers
│
├── scripts/                             # 🧪 Maintenance & Seeding Utilities
│   ├── seed_agent_data.py               # Generates test agent environment & logs
│   ├── seed_blogs.py                    # Seeds starter travel blog articles
│   ├── seed_enhanced_packages.py        # Populates Hajj & Umrah package catalogs
│   ├── seed_realtime_data.py            # Generates dummy financial transactions
│   └── seed_visa_applications.py        # Seeds sample visa application records
│
└── tests/                               # 🛡️ Automated Pytest Test Suite
    ├── test_accounts.py                 # RBAC & wallet ledger validation
    ├── test_bookings.py                 # Order placement & seat decrement checks
    └── test_fastapi_endpoints.py        # Async endpoint latency tests
```

---

## 🛠️ Complete Tech Stack

| Domain | Technology | Usage in Platform |
|---|---|---|
| **Core Backend** | Python 3.10+ / 3.14 | Application engine, analytical processing & background workers |
| **Web Framework** | Django 5.0+ | Core CMS, Admin SPA, User RBAC, ORM migrations & security |
| **Async Microservice** | FastAPI | High-concurrency endpoints, RAG queries & package checkouts |
| **Task Queue** | Celery + Redis | Asynchronous email delivery, PDF compiling & background jobs |
| **Database** | PostgreSQL 14+ | Primary transactional database engine |
| **Vector DB** | pgvector | Storing and querying 384-dimensional package vector embeddings |
| **AI / RAG** | LangChain + MiniLM-L6 | Natural language processing & vector similarity search |
| **Financial Engine** | Pandas & NumPy | High-speed in-memory ledger analysis & custom billing math |
| **Frontend** | HTML5, Tailwind CSS, JS | Responsive 3-tier dashboards, Chart.js graphs & SVG print templates |
| **DevOps** | Docker & Docker Compose | Multi-container production deployment |
| **Web Server** | Nginx | Reverse proxy, SSL termination, static file serving & rate limiting |

---

## 🔌 API Reference & Core Endpoints

### 🏛️ Django Core Endpoints (Port `8000`)
| HTTP Method | Endpoint | Description | Access Level |
|---|---|---|---|
| `POST` | `/accounts/login/` | Authenticates user & routes to role workspace | Public |
| `POST` | `/accounts/verify-otp/` | Non-blocking OTP code validation | Authenticated |
| `GET` | `/dashboard/admin/` | Single Page Executive Admin Dashboard | `super_admin` |
| `GET` | `/dashboard/agent/` | B2B Partner Agent Workspace | `agent` |
| `GET` | `/dashboard/customer/` | B2C Traveler Dashboard | `customer` |
| `POST` | `/dashboard/admin/bills/create/` | Generates official custom bill (`BILL-YYYY-XXXX`) | `super_admin` |
| `POST` | `/dashboard/admin/agents/<id>/approve/` | Approves pending B2B partner account | `super_admin` |
| `GET` | `/approval-letter/visa/<id>/` | Renders printable official Visa Approval Letter | Authenticated |

### ⚡ FastAPI Async Endpoints (Port `8001`)
| HTTP Method | Endpoint | Description | Response Time |
|---|---|---|---|
| `POST` | `/api/v1/chatbot/query` | Executes AI vector search & returns answer | `<150ms` |
| `GET` | `/api/v1/packages/search` | Async package catalog filter by vector distance | `<20ms` |
| `POST` | `/api/v1/bookings/checkout` | High-frequency package reservation | `<35ms` |
| `GET` | `/api/v1/visa/status/<app_id>` | Instant non-blocking visa application lookup | `<15ms` |

---

## 🚀 Step-by-Step Installation & Local Setup

### 1. System Prerequisites
Ensure the following tools are installed on your host system:
- **Python 3.10+**
- **PostgreSQL 14+** (with `pgvector` extension enabled)
- **Redis Server 7+**
- **Git**

---

### 2. Repository Cloning & Environment Setup

```bash
# Clone repository
git clone https://github.com/danishmalik7570-a11y/-Golden-Star-Travel-Network-B2B2C-Multi-Tenant-Travel-Financial-Platform.git
cd -Golden-Star-Travel-Network-B2B2C-Multi-Tenant-Travel-Financial-Platform

# Create virtual environment
python -m venv venv

# Activate Virtual Environment
# Windows PowerShell:
.\venv\Scripts\Activate.ps1
# Linux / macOS:
source venv/bin/activate

# Install core dependencies
pip install -r requirements.txt
pip install -r requirements-ai.txt
```

---

### 3. Environment Variables Configuration

Create a `.env` file in the root directory by copying `.env.example`:

```bash
cp .env.example .env
```

Configure your local database credentials inside `.env`:

```env
SECRET_KEY=your-super-secret-django-key
DEBUG=True

# Database Configuration
DB_NAME=travel_db
DB_USER=postgres
DB_PASSWORD=your_postgres_password
DB_HOST=127.0.0.1
DB_PORT=5432

# Redis & Broker Configuration
REDIS_URL=redis://127.0.0.1:6379/0
CELERY_BROKER_URL=redis://127.0.0.1:6379/0

# AI Engine Configuration
OPENAI_API_KEY=your_optional_openai_api_key
```

---

### 4. Database Migration & Data Seeding

Initialize relational tables and seed system metrics:

```bash
# Change directory to Django core
cd core_admin

# Apply database migrations
python manage.py migrate

# Seed default blogs, reviews, and package catalogs
python seed_blogs.py
python seed_reviews.py
```

To seed test agent data (populates agent `Danish`, password: `password123` with sample bookings, visas, and flight quotes), run:

```bash
# From root directory:
python scripts/seed_agent_data.py
```

---

### 5. Launching Local Microservices

Open separate terminal windows with active virtual environment for each component:

#### Service 1: Django Core Engine (Port 8000)
```bash
cd core_admin
python manage.py runserver 127.0.0.1:8000
```

#### Service 2: FastAPI Async Engine (Port 8001)
```bash
uvicorn fast_api.main:app --host 127.0.0.1 --port 8001 --reload
```

#### Service 3: Celery Distributed Worker
```bash
cd core_admin
celery -A config worker --loglevel=info
```

#### Service 4: Redis Storage Service
```bash
redis-server
```

---

## 🧪 Testing & Code Quality Suite

Execute the automated test suite powered by **Pytest**:

```bash
# Run full system test suite
pytest tests/

# Execute specific module tests
pytest tests/test_accounts.py
```

For code formatting and linting:

```bash
# Code formatting check
black --check .

# High-speed python linting
ruff check .
```

---

## 🐳 Docker Production Deployment

Deploy the complete multi-container stack using **Docker Compose**:

```bash
# Build and launch all services in detached mode
docker-compose up -d --build

# View container logs
docker-compose logs -f
```

The `docker-compose.yml` automatically provisions:
1. `db`: PostgreSQL 14 with `pgvector` support.
2. `redis`: Redis 7 in-memory data store.
3. `web`: Django core application Gunicorn server.
4. `fastapi`: FastAPI async Uvicorn service.
5. `celery_worker`: Background job consumer process.
6. `nginx`: Nginx reverse proxy routing requests to appropriate ports.

---

## 👨‍💻 Developed By

**Muhammad Danish**  
*Lead Full-Stack Architect & AI System Engineer*

- **Portfolio / GitHub:** [github.com/danishmalik7570-a11y](https://github.com/danishmalik7570-a11y)
- **Specializations:** Python, Django Core Architectures, Asynchronous FastAPI Services, Vector Search RAG Engines, Financial & Enterprise Software Design.

---

## 📜 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

*Copyright © 2026 Muhammad Danish. All Rights Reserved.*
