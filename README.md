<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=12&height=200&section=header&text=FrontDesk%20AI&fontSize=72&fontAlignY=35&animation=twinkling&desc=Your%2024/7%20Intelligent%20Voice%20Receptionist&descAlignY=55&descSize=16" alt="banner"/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=26&duration=2500&pause=800&color=6366F1&center=true&vCenter=true&width=700&lines=AI-Powered+Voice+Assistant;Real-Time+Supervisor+Escalation;Built+with+FastAPI%2C+LiveKit%2C+and+Gemini" alt="typing" />

<br/>

<p>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/FastAPI-0.115-009688?style=for-the-badge&logo=fastapi&logoColor=white"/>
  <img src="https://img.shields.io/badge/Next.js-16.0-000000?style=for-the-badge&logo=next.js&logoColor=white"/>
  <img src="https://img.shields.io/badge/PostgreSQL-15-316192?style=for-the-badge&logo=postgresql&logoColor=white"/>
  <img src="https://img.shields.io/badge/LiveKit-Voice-FF5E5B?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Gemini-2.0-4285F4?style=for-the-badge&logo=google&logoColor=white"/>
  <img src="https://img.shields.io/badge/License-MIT-success?style=for-the-badge"/>
</p>

[Features](#-features) ? [Quick Start](#-quick-start) ? [Architecture](#-architecture) ? [API Documentation](#-api-documentation)

</div>

---

## ?? Overview

FrontDesk AI is a production-ready, full-stack AI-powered voice assistant system that serves as an intelligent 24/7 receptionist. It uses natural language processing to answer customer inquiries from a knowledge base and seamlessly escalates complex questions to human supervisors through a real-time web dashboard.

### What It Does

- **Voice Conversations**: Real-time voice interactions using LiveKit and Google Gemini
- **Knowledge Management**: Dynamic knowledge base with CRUD operations
- **Smart Escalation**: Automatic escalation to supervisors when AI confidence is low
- **Web Dashboard**: Modern Next.js dashboard for supervisors to manage requests and analytics
- **Analytics**: Comprehensive metrics and insights on call performance

### Key Technologies

- **Backend**: FastAPI (Python) with PostgreSQL and Redis
- **Voice Agent**: LiveKit Agents with Google Gemini 2.0 Flash Experimental
- **Frontend**: Next.js 16 with TypeScript and Tailwind CSS
- **Architecture**: Clean Architecture with Repository Pattern and Dependency Injection

---

## ? Features

### ?? Voice Assistant
- Natural voice conversations powered by Google Gemini
- Real-time speech recognition and synthesis
- Context-aware responses using business configuration
- Professional greeting system

### ?? Knowledge Base
- Dynamic Q&A management
- Search functionality
- Automatic learning from supervisor answers
- YAML-based business configuration

### ?? Escalation System
- Automatic escalation when AI confidence is low
- Real-time supervisor notifications
- Background monitoring for supervisor responses
- Automatic answer delivery to customers

### ?? Analytics Dashboard
- Real-time metrics and KPIs
- Response time tracking
- Knowledge base growth visualization
- Help request analytics
- Resolution time widgets

### ?? User Management
- Role-based access control (Admin, Supervisor)
- User approval workflow
- Secure authentication with JWT tokens
- Session management

---

## ?? Quick Start

### Prerequisites

- Python 3.10+
- Node.js 18+
- Docker and Docker Compose
- PostgreSQL 15+ (or use Docker)
- Redis (or use Docker)
- LiveKit account (for voice functionality)
- Google Gemini API key

### Installation

#### 1. Clone the Repository

```bash
git clone <repository-url>
cd FrontDesk_AI_Voice_Assistant
```

#### 2. Backend Setup

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Frontend Setup

```bash
cd frontend
npm install
cd ..
```

#### 4. Environment Configuration

Create a `.env` file in the root directory:

```bash
# Database
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/frontdesk

# Redis
REDIS_URL=redis://localhost:6379/0
CELERY_BROKER_URL=redis://localhost:6379/1
CELERY_RESULT_BACKEND=redis://localhost:6379/2

# LiveKit (Required for voice agent)
LIVEKIT_URL=wss://your-livekit-server.com
LIVEKIT_API_KEY=your-api-key
LIVEKIT_API_SECRET=your-api-secret

# Google Gemini (Required for voice agent)
GOOGLE_API_KEY=your-google-api-key

# Security
SECRET_KEY=your-secret-key-change-in-production
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# Application
DEBUG=True
ENVIRONMENT=development
```

#### 5. Database Initialization

```bash
# Using Docker Compose (Recommended)
docker-compose up -d postgres redis

# Or initialize manually
# Run migrations if using Alembic, or create tables manually
```

#### 6. Run the Application

**Option A: Using Docker Compose (Recommended)**

```bash
docker-compose up
```

This will start:
- PostgreSQL database
- Redis cache
- FastAPI backend (port 8000)
- Voice agent service
- Celery worker

**Option B: Manual Start**

```bash
# Terminal 1: Start FastAPI backend
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# Terminal 2: Start voice agent
python -m app.agents.voice_agent start

# Terminal 3: Start Celery worker (optional)
celery -A app.tasks.celery_app worker --loglevel=info

# Terminal 4: Start frontend
cd frontend
npm run dev
```

### Access the Application

- **API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs (Swagger UI)
- **Frontend Dashboard**: http://localhost:3000

### Default Accounts

After first run, create accounts through the API:

```bash
# Register admin (first user becomes admin)
POST /api/v1/auth/signup
{
  "username": "admin",
  "email": "admin@example.com",
  "password": "admin123",
  "full_name": "Admin User"
}

# Register supervisor
POST /api/v1/auth/signup
{
  "username": "supervisor",
  "email": "supervisor@example.com",
  "password": "super123",
  "full_name": "Supervisor User"
}
```

---

## ?? Project Structure

```
FrontDesk_AI_Voice_Assistant/
??? app/                      # Backend application
?   ??? agents/              # Voice agent implementation
?   ?   ??? voice_agent.py   # Main agent entry point
?   ?   ??? context.py       # Agent context management
?   ?   ??? tools/           # Agent tools (search, escalation)
?   ?   ??? monitors/        # Background monitoring
?   ??? api/                 # API layer
?   ?   ??? v1/              # API v1 routes
?   ?   ?   ??? routes/      # Endpoint implementations
?   ?   ?   ??? schemas/     # Pydantic models
?   ?   ??? middleware/      # Middleware (auth, error handling)
?   ??? core/                # Core infrastructure
?   ?   ??? config.py        # Configuration management
?   ?   ??? database.py      # Database setup
?   ?   ??? cache.py         # Redis cache
?   ?   ??? security.py      # Authentication utilities
?   ??? models/              # SQLAlchemy ORM models
?   ??? repositories/        # Data access layer
?   ??? services/           # Business logic layer
?   ??? main.py             # FastAPI application factory
??? frontend/                # Next.js frontend
?   ??? app/                # Next.js app directory
?   ??? components/         # React components
?   ??? lib/                # Utilities and API client
??? docker/                 # Dockerfiles
??? requirements/           # Python dependencies
??? docker-compose.yml     # Docker Compose configuration
```

---

## ?? API Documentation

### Authentication Endpoints

- `POST /api/v1/auth/login` - Login user
- `POST /api/v1/auth/signup` - Register new user
- `GET /api/v1/auth/me` - Get current user info
- `GET /api/v1/auth/users` - List all users (Admin only)

### Knowledge Base Endpoints

- `GET /api/v1/knowledge` - List all KB entries
- `POST /api/v1/knowledge` - Create new KB entry
- `GET /api/v1/knowledge/{id}` - Get specific KB entry
- `PUT /api/v1/knowledge/{id}` - Update KB entry
- `DELETE /api/v1/knowledge/{id}` - Delete KB entry
- `POST /api/v1/knowledge/search` - Search KB entries

### Help Request Endpoints

- `GET /api/v1/requests` - List help requests
- `POST /api/v1/requests` - Create help request
- `GET /api/v1/requests/{id}` - Get specific request
- `POST /api/v1/requests/{id}/resolve` - Resolve request with answer
- `GET /api/v1/requests/customer/{customer_id}` - Get customer's requests

### Analytics Endpoints

- `GET /api/v1/analytics/response-time-breakdown` - Response time metrics

Full API documentation is available at `/docs` when the server is running.

---

## ??? Architecture

The project follows **Clean Architecture** principles with clear separation of concerns:

```
???????????????????????????????????????????????
?         Presentation Layer                  ?
?  (Next.js Frontend + API Routes)           ?
???????????????????????????????????????????????
                  ?
???????????????????????????????????????????????
?         Application Layer                   ?
?    (Services - Business Logic)              ?
???????????????????????????????????????????????
                  ?
???????????????????????????????????????????????
?         Domain Layer                        ?
?    (Models - Business Entities)             ?
???????????????????????????????????????????????
                  ?
???????????????????????????????????????????????
?         Infrastructure Layer                 ?
?  (Repositories - Data Access)              ?
???????????????????????????????????????????????
```

**Key Design Patterns:**
- Repository Pattern (data access abstraction)
- Service Layer Pattern (business logic encapsulation)
- Dependency Injection (loose coupling)
- Strategy Pattern (configurable business rules)
- Observer Pattern (event handling)

For detailed architecture documentation, see [ARCHITECTURE.md](./ARCHITECTURE.md).

---

## ?? Testing

```bash
# Run backend tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run frontend tests
cd frontend
npm test
```

---

## ?? Docker Deployment

### Development

```bash
docker-compose up
```

### Production

```bash
docker-compose -f docker-compose.scale.yml up -d
```

The Docker setup includes:
- PostgreSQL database
- Redis cache
- FastAPI backend
- Voice agent service
- Celery worker for background tasks

---

## ?? Security

- **Authentication**: JWT-based authentication
- **Password Hashing**: bcrypt with configurable rounds
- **CORS**: Configurable CORS settings
- **Input Validation**: Pydantic models for request validation
- **SQL Injection Protection**: SQLAlchemy ORM with parameterized queries
- **Role-Based Access Control**: Admin and Supervisor roles

---

## ?? Monitoring & Logging

- **Structured Logging**: JSON-formatted logs
- **Health Checks**: `/health` endpoint
- **Error Tracking**: Custom exception handlers
- **Request Monitoring**: Middleware for request logging

---

## ?? Development

### Code Style

- **Backend**: Follow PEP 8, use type hints
- **Frontend**: ESLint and Prettier configured
- **Formatting**: Black for Python, Prettier for TypeScript

### Git Workflow

```bash
# Create feature branch
git checkout -b feature/your-feature-name

# Commit changes
git commit -m "feat: add your feature"

# Push and create PR
git push origin feature/your-feature-name
```

---

## ?? Troubleshooting

### Common Issues

**Port already in use**
```bash
# Change ports in docker-compose.yml or .env
PORT=8001  # Backend
PORT=3001  # Frontend
```

**Database connection errors**
```bash
# Ensure PostgreSQL is running
docker-compose up -d postgres

# Check connection string in .env
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/frontdesk
```

**LiveKit connection issues**
```bash
# Verify LiveKit credentials in .env
LIVEKIT_URL=wss://your-livekit-server.com
LIVEKIT_API_KEY=your-key
LIVEKIT_API_SECRET=your-secret
```

**Agent not starting**
```bash
# Check all required environment variables
python -m app.agents.voice_agent start --verbose
```

---

## ?? License

MIT License - feel free to use this project for personal or commercial purposes.

---

## ?? Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## ?? Support

For issues, questions, or contributions:
- Open an issue on GitHub
- Check the [ARCHITECTURE.md](./ARCHITECTURE.md) for detailed system documentation

---

<div align="center">

<img src="https://user-images.githubusercontent.com/74038190/212284100-561aa473-3905-4a80-b561-0d28506553ee.gif" width="900" alt="hero-gif">

### Built with ?? to make customer support effortless

If this project helps you, please ? the repo.

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&height=100&section=footer" alt="footer"/>

</div>
