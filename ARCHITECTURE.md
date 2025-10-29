# ?? FrontDesk AI - Complete Architecture Documentation

## Table of Contents

1. [System Overview](#system-overview)
2. [High-Level Architecture](#high-level-architecture)
3. [Component Architecture](#component-architecture)
4. [Data Flow](#data-flow)
5. [Technology Stack](#technology-stack)
6. [Design Patterns](#design-patterns)
7. [Database Schema](#database-schema)
8. [API Architecture](#api-architecture)
9. [Voice Agent Architecture](#voice-agent-architecture)
10. [Frontend Architecture](#frontend-architecture)
11. [Security Architecture](#security-architecture)
12. [Scalability & Performance](#scalability--performance)
13. [Deployment Architecture](#deployment-architecture)

---

## System Overview

FrontDesk AI is a production-ready, full-stack AI voice assistant system designed to provide 24/7 customer support through natural voice conversations. The system intelligently answers questions from a knowledge base and escalates complex queries to human supervisors through a real-time web dashboard.

### Core Functionality

1. **Voice Conversations**: Real-time voice interactions between customers and AI agent
2. **Knowledge Base Management**: Dynamic Q&A database with search capabilities
3. **Intelligent Escalation**: Automatic escalation to supervisors when needed
4. **Supervisor Dashboard**: Web interface for managing requests and analytics
5. **Analytics & Reporting**: Comprehensive metrics and insights

### System Requirements

- **Availability**: 24/7 operation
- **Scalability**: Handle multiple concurrent voice sessions
- **Performance**: Sub-second response times for knowledge base queries
- **Reliability**: Automatic recovery from failures
- **Security**: Role-based access control and secure authentication

---

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         FrontDesk AI System                                 │
└─────────────────────────────────────────────────────────────────────────────┘
│                                                                             │
│  ┌────────────┐          ┌────────────┐    ┌─────────────────┐            │
│  │  Customer  │          │   Voice    │    │  Supervisor    │            │
│  │   (Phone)  │──────────▶│   Agent    │────▶│  Dashboard     │            │
│  │            │  LiveKit  │  (LiveKit) │    │  (Next.js)     │            │
│  └────────────┘          └────────────┘    └─────────────────┘            │
│                                   │                                         │
│                                   │                                         │
│                          ┌──────────────────┐                              │
│                          │  FastAPI Backend │                              │
│                          │  ┌──────────────┐ │                              │
│                          │  │  API Layer  │ │                              │
│                          │  └──────────────┘ │                              │
│                          │        │          │                              │
│                          │  ┌──────────────┐ │                              │
│                          │  │  Service     │ │                              │
│                          │  │   Layer      │ │                              │
│                          │  └──────────────┘ │                              │
│                          │        │          │                              │
│                          │  ┌──────────────┐ │                              │
│                          │  │Repository    │ │                              │
│                          │  │   Layer      │ │                              │
│                          │  └──────────────┘ │                              │
│                          └──────────────────┘                              │
│                                   │                                         │
│                          ┌──────────────────┐                              │
│                          │   PostgreSQL     │                              │
│                          │    Database      │                              │
│                          └──────────────────┘                              │
│                                                                             │
│  ┌────────────┐    ┌────────────┐    ┌────────────┐                        │
│  │    Redis   │    │   Celery   │    │  LiveKit   │                        │
│  │   (Cache)  │    │   (Tasks)  │    │   (Voice)  │                        │
│  └────────────┘    └────────────┘    └────────────┘                        │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```
┌───────────────────────────────────────────────────────────────────────────┐
│                         FrontDesk AI System                                 │
┌───────────────────────────────────────────────────────────────────────────┐
│                                                                             │
?  ??????????????          ??????????????    ???????????????????            ?
?  ?  Customer  ?          ?   Voice    ?    ?  Supervisor    ?            ?
?  ?   (Phone)  ?????????????   Agent    ???????  Dashboard     ?            ?
?  ?            ?  LiveKit  ?  (LiveKit) ?    ?  (Next.js)     ?            ?
?  ??????????????          ??????????????    ???????????????????            ?
?                                   ?                                         ?
?                                   ?                                         ?
?                          ????????????????????                              ?
?                          ?  FastAPI Backend ?                              ?
?                          ?  ???????????????? ?                              ?
?                          ?  ?  API Layer  ? ?                              ?
?                          ?  ???????????????? ?                              ?
?                          ?        ?          ?                              ?
?                          ?  ???????????????? ?                              ?
?                          ?  ?  Service     ? ?                              ?
?                          ?  ?   Layer      ? ?                              ?
?                          ?  ???????????????? ?                              ?
?                          ?        ?          ?                              ?
?                          ?  ???????????????? ?                              ?
?                          ?  ?Repository    ? ?                              ?
?                          ?  ?   Layer      ? ?                              ?
?                          ?  ???????????????? ?                              ?
?                          ????????????????????                              ?
?                                   ?                                         ?
?                          ????????????????????                              ?
?                          ?   PostgreSQL     ?                              ?
?                          ?    Database      ?                              ?
?                          ????????????????????                              ?
│                                                                             │
?  ??????????????    ??????????????    ??????????????                        ?
?  ?    Redis   ?    ?   Celery   ?    ?  LiveKit   ?                        ?
?  ?   (Cache)  ?    ?   (Tasks)  ?    ?   (Voice)  ?                        ?
?  ??????????????    ??????????????    ??????????????                        ?
│                                                                             │
┌───────────────────────────────────────────────────────────────────────────┐
```

### Architecture Layers

1. **Presentation Layer**
   - Next.js frontend (dashboard)
   - LiveKit voice client

2. **Application Layer**
   - FastAPI REST API
   - Voice Agent Service
   - Business logic services

3. **Domain Layer**
   - SQLAlchemy ORM models
   - Business entities

4. **Infrastructure Layer**
   - PostgreSQL database
   - Redis cache
   - External APIs (LiveKit, Google Gemini)

---

## Component Architecture

### Backend Components

#### 1. FastAPI Application (`app/main.py`)

**Responsibility**: Application factory and configuration

**Key Features**:
- Application lifecycle management (startup/shutdown)
- Middleware configuration (CORS, authentication, error handling)
- Route registration
- Dependency injection setup

**Key Components**:
```python
- Lifespan context manager: Handles startup/shutdown
- CORS middleware: Cross-origin resource sharing
- Auth middleware: JWT authentication
- Exception handlers: Unified error handling
```

#### 2. Core Infrastructure (`app/core/`)

**Configuration Management** (`config.py`):
- Pydantic Settings for environment variables
- Type-safe configuration with validation
- Caching of settings instance

**Database** (`database.py`):
- SQLAlchemy async session management
- Database connection pooling
- Automatic table creation

**Cache** (`cache.py`):
- Redis connection management
- Cache service abstraction
- TTL support

**Security** (`security.py`):
- Password hashing (bcrypt)
- JWT token generation and validation
- Token refresh logic

**Logging** (`logging.py`):
- Structured logging (JSON format)
- Log level configuration
- Request/response logging

**Events** (`events.py`):
- Event dispatcher (Observer Pattern)
- Event publishing/subscription
- Notification system integration

#### 3. API Layer (`app/api/`)

**Route Structure**:
```
/api/v1/
??? /auth          # Authentication endpoints
??? /knowledge     # Knowledge base endpoints
??? /requests      # Help request endpoints
??? /analytics     # Analytics endpoints
```

**Middleware**:
- **Auth Middleware** (`middleware/auth.py`):
  - JWT token validation
  - Role-based access control
  - Public route exemption

- **Error Handler** (`middleware/error_handler.py`):
  - Custom exception handling
  - Validation error formatting
  - HTTP exception mapping

**Dependencies** (`v1/dependencies.py`):
- Database session injection
- Service layer instantiation
- Current user extraction
- Repository creation

#### 4. Domain Models (`app/models/`)

**User Model** (`user.py`):
```python
- id: Primary key
- username: Unique username
- email: Unique email
- password_hash: Bcrypt hashed password
- role: Enum (admin, supervisor)
- status: Enum (approved, pending, rejected)
- help_requests: Relationship to resolved requests
```

**Knowledge Base Model** (`knowledge.py`):
```python
- id: Primary key
- question: Q&A question text
- answer: Q&A answer text
- source: Enum (manual, ai)
- created_at/updated_at: Timestamps
```

**Help Request Model** (`request.py`):
```python
- id: Primary key
- customer_id: Customer identifier
- question: Customer's question
- status: Enum (pending, resolved, cancelled)
- answer: Supervisor's answer (when resolved)
- resolved_by: Foreign key to User
- resolved_at: Resolution timestamp
```

#### 5. Repository Layer (`app/repositories/`)

**Purpose**: Data access abstraction

**Base Repository** (`base.py`):
- Generic CRUD operations
- Async session management
- Type-safe operations

**Knowledge Repository** (`knowledge_repository.py`):
- `find_by_question()`: Exact question lookup
- `search()`: Full-text search with LIKE fallback
- `get_recent()`: Recent entries retrieval

**Request Repository** (`request_repository.py`):
- `find_by_customer()`: Customer's requests
- `find_unresolved()`: Pending requests
- `update_status()`: Status transitions

**User Repository** (`user_repository.py`):
- `find_by_username()`: Username lookup
- `find_by_email()`: Email lookup
- `find_pending()`: Approval workflow

#### 6. Service Layer (`app/services/`)

**Purpose**: Business logic encapsulation

**Knowledge Service** (`knowledge_service.py`):
- Entry creation with validation
- Duplicate detection
- Search with caching
- Cache invalidation

**Request Service** (`request_service.py`):
- Request creation
- Status management
- Resolution workflow
- Customer history

**Auth Service** (`auth_service.py`):
- User registration
- Login with JWT generation
- Password verification
- Role assignment logic

**Analytics Service** (`analytics_service.py`):
- Response time calculations
- Request statistics
- Knowledge base metrics
- Performance analytics

### Voice Agent Components (`app/agents/`)

#### 1. Voice Agent (`voice_agent.py`)

**Entry Point**: `entrypoint(ctx: JobContext)`

**Responsibilities**:
- LiveKit room connection
- Customer identification
- Agent context creation
- Service initialization
- Session management

**Flow**:
```
1. Connect to LiveKit room
2. Wait for customer participant
3. Create agent context (no global state)
4. Initialize services (dependency injection)
5. Create agent with instructions and tools
6. Start AgentSession with Gemini
7. Monitor supervisor responses (background task)
8. Handle session lifecycle
```

#### 2. Agent Context (`context.py`)

**Purpose**: State management without globals

**Properties**:
- `customer_id`: Customer identifier
- `session_id`: LiveKit session ID
- `room_name`: LiveKit room name
- `start_time`: Session start timestamp
- `knowledge_service`: Injected service
- `request_service`: Injected service

#### 3. Agent Tools (`tools/`)

**Knowledge Search Tool** (`knowledge_search.py`):
- Searches knowledge base for answers
- Returns formatted results to agent
- Handles not found scenarios

**Escalation Tool** (`escalation.py`):
- Creates help request in database
- Triggers supervisor notification
- Returns escalation confirmation

#### 4. Agent Monitors (`monitors/`)

**Supervisor Monitor** (`supervisor_monitor.py`):
- Background task monitoring database
- Polls for resolved requests
- Delivers answers to customers
- Auto-learns from supervisor answers

#### 5. Prompt Builder (`prompt_builder.py`)

**Purpose**: Dynamic prompt generation from business config

**Features**:
- Business-specific instructions
- Service and policy integration
- Agent personality configuration
- Escalation instructions

#### 6. Greeting Manager (`greeting_manager.py`)

**Purpose**: Configurable greeting system

**Features**:
- Business-specific greetings
- Professional tone configuration
- Strategy pattern for different greeting styles

### Frontend Components

#### Next.js Application Structure

```
frontend/
??? app/                    # Next.js App Router
?   ??? page.tsx           # Dashboard home
?   ??? login/             # Authentication
?   ??? knowledge-base/    # KB management
?   ??? help-requests/     # Request management
?   ??? analytics/         # Analytics dashboard
?   ??? settings/          # Settings page
??? components/            # React components
?   ??? dashboard.tsx      # Main dashboard
?   ??? sidebar.tsx        # Navigation
?   ??? kpi-cards.tsx      # Metrics cards
?   ??? ui/                # shadcn/ui components
??? lib/                   # Utilities
    ??? api.ts             # API client
    ??? auth-context.tsx   # Auth context
```

**Key Features**:
- Server-side rendering (SSR)
- Client-side state management
- Real-time updates
- Responsive design (Tailwind CSS)
- Type-safe API calls

---

## Data Flow

### 1. Voice Conversation Flow

```
Customer Call
    ?
    ?
LiveKit Connection
    ?
    ?
Agent Entry Point
    ?
    ??? Create Agent Context
    ??? Initialize Services
    ??? Load Business Config
    ??? Start Gemini Session
         ?
         ?
    Customer Question
         ?
         ??? Knowledge Search Tool
         ?    ?
         ?    ??? Found ? Return Answer
         ?    ??? Not Found ? Escalation Tool
         ?         ?
         ?         ??? Create Help Request
         ?         ??? Notify Supervisor
         ?         ??? Wait for Resolution
         ?              ?
         ?              ?
         ??? Supervisor Monitor (Background)
              ?
              ??? Poll Database
              ??? Detect Resolution
              ??? Deliver Answer to Customer
```

### 2. Knowledge Base Creation Flow

```
Frontend Form
    ?
    ?
POST /api/v1/knowledge
    ?
    ??? Auth Middleware (JWT validation)
    ?
    ?
Knowledge Route Handler
    ?
    ??? Validate Input (Pydantic)
    ?
    ?
Knowledge Service
    ?
    ??? Validate Business Rules
    ??? Check Duplicates
    ?
    ?
Knowledge Repository
    ?
    ??? Database Query
    ?
    ?
PostgreSQL
    ?
    ??? Return Result
    ?
    ?
Cache Invalidation
    ?
    ?
Response to Frontend
```

### 3. Supervisor Resolution Flow

```
Supervisor Dashboard
    ?
    ??? View Pending Requests
    ?
    ?
POST /api/v1/requests/{id}/resolve
    ?
    ??? Auth Middleware
    ?
    ?
Request Service
    ?
    ??? Update Request Status
    ??? Store Answer
    ?
    ?
Request Repository
    ?
    ??? Database Update
    ?
    ?
Supervisor Monitor (Background)
    ?
    ??? Poll Database
    ??? Detect New Resolution
    ?
    ?
Agent Session
    ?
    ??? Deliver Answer to Customer
    ?
    ?
Knowledge Service (Optional)
    ?
    ??? Auto-learn from Answer
```

---

## Technology Stack

### Backend

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Framework** | FastAPI 0.115+ | High-performance async web framework |
| **Database** | PostgreSQL 15 | Relational database with full-text search |
| **Cache** | Redis 7 | Caching and session storage |
| **ORM** | SQLAlchemy 2.0 (async) | Database abstraction |
| **Validation** | Pydantic | Request/response validation |
| **Authentication** | JWT | Token-based authentication |
| **Task Queue** | Celery | Background job processing |
| **Voice** | LiveKit Agents | Real-time voice processing |
| **AI** | Google Gemini 2.0 Flash | Natural language processing |

### Frontend

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Framework** | Next.js 16 | React framework with SSR |
| **Language** | TypeScript | Type safety |
| **Styling** | Tailwind CSS | Utility-first CSS |
| **UI Components** | shadcn/ui | Accessible component library |
| **Charts** | Recharts | Data visualization |
| **Forms** | React Hook Form | Form management |
| **Validation** | Zod | Schema validation |

### Infrastructure

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Containerization** | Docker | Application packaging |
| **Orchestration** | Docker Compose | Multi-container management |
| **Database** | PostgreSQL | Persistent storage |
| **Cache** | Redis | Caching layer |
| **Voice Server** | LiveKit | WebRTC voice server |

---

## Design Patterns

### 1. Repository Pattern

**Implementation**: `app/repositories/`

**Purpose**: Abstract database operations

**Benefits**:
- Testability (mock repositories)
- Flexibility (easy database swap)
- Separation of concerns

**Example**:
```python
class KnowledgeBaseRepository(BaseRepository[KnowledgeBaseEntry]):
    async def search(self, query: str) -> List[KnowledgeBaseEntry]:
        # Database-specific implementation
```

### 2. Service Layer Pattern

**Implementation**: `app/services/`

**Purpose**: Encapsulate business logic

**Benefits**:
- Business rule centralization
- Transaction management
- Cache integration

**Example**:
```python
class KnowledgeBaseService:
    async def create_entry(self, question: str, answer: str):
        # Validate, check duplicates, create, invalidate cache
```

### 3. Dependency Injection

**Implementation**: FastAPI dependencies

**Purpose**: Loose coupling and testability

**Example**:
```python
async def get_knowledge_service(db: AsyncSession = Depends(get_db)):
    repo = KnowledgeBaseRepository(db)
    cache = await get_cache_service()
    return KnowledgeBaseService(repo, cache)
```

### 4. Strategy Pattern

**Implementation**: Business configuration system

**Purpose**: Configurable business rules

**Example**:
```python
class BusinessConfigFactory:
    @staticmethod
    def load_from_env() -> BusinessConfig:
        # Load from YAML or environment
```

### 5. Observer Pattern

**Implementation**: Event dispatcher

**Purpose**: Decoupled event handling

**Example**:
```python
event_dispatcher.subscribe(console_notifier.send)
event_dispatcher.publish(RequestResolvedEvent(...))
```

### 6. Factory Pattern

**Implementation**: Agent prompt builder

**Purpose**: Complex object creation

**Example**:
```python
class AgentPromptBuilder:
    @classmethod
    def from_config(cls, config: BusinessConfig):
        # Build prompt from configuration
```

---

## Database Schema

### Tables

#### `supervisors` (Users Table)

```sql
CREATE TABLE supervisors (
    id SERIAL PRIMARY KEY,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(200) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'supervisor',
    status VARCHAR(20) NOT NULL DEFAULT 'pending',
    bio TEXT,
    profile_pic TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_supervisors_username ON supervisors(username);
CREATE INDEX idx_supervisors_email ON supervisors(email);
```

#### `knowledge_base`

```sql
CREATE TABLE knowledge_base (
    id SERIAL PRIMARY KEY,
    question VARCHAR(500) NOT NULL,
    answer TEXT NOT NULL,
    source VARCHAR(20) DEFAULT 'manual',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_knowledge_base_question ON knowledge_base(question);
```

#### `help_requests`

```sql
CREATE TABLE help_requests (
    id SERIAL PRIMARY KEY,
    customer_id VARCHAR(200) NOT NULL,
    question TEXT NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'pending',
    answer TEXT,
    resolved_by INTEGER REFERENCES supervisors(id),
    resolved_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_help_requests_customer ON help_requests(customer_id);
CREATE INDEX idx_help_requests_status ON help_requests(status);
```

### Relationships

- `help_requests.resolved_by` ? `supervisors.id` (Foreign Key)
- Many-to-One: Multiple requests can be resolved by one supervisor

---

## API Architecture

### RESTful Design Principles

- **Resource-based URLs**: `/api/v1/knowledge`, `/api/v1/requests`
- **HTTP Methods**: GET, POST, PUT, DELETE
- **Status Codes**: Proper HTTP status codes
- **JSON Responses**: Consistent response format

### Authentication

**Flow**:
```
1. POST /api/v1/auth/login
   ? Returns: { access_token, refresh_token, user }

2. Include token in header:
   Authorization: Bearer <access_token>

3. Middleware validates token
4. Extracts user information
5. Injects user into route handler
```

### API Endpoints

#### Authentication

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/api/v1/auth/login` | User login | No |
| POST | `/api/v1/auth/signup` | User registration | No |
| GET | `/api/v1/auth/me` | Current user info | Yes |
| GET | `/api/v1/auth/users` | List users | Admin |

#### Knowledge Base

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/api/v1/knowledge` | List entries | Yes |
| POST | `/api/v1/knowledge` | Create entry | Yes |
| GET | `/api/v1/knowledge/{id}` | Get entry | Yes |
| PUT | `/api/v1/knowledge/{id}` | Update entry | Yes |
| DELETE | `/api/v1/knowledge/{id}` | Delete entry | Yes |
| POST | `/api/v1/knowledge/search` | Search entries | Yes |

#### Help Requests

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/api/v1/requests` | List requests | Yes |
| POST | `/api/v1/requests` | Create request | Yes |
| GET | `/api/v1/requests/{id}` | Get request | Yes |
| POST | `/api/v1/requests/{id}/resolve` | Resolve request | Yes |

### Response Format

**Success Response**:
```json
{
  "id": 1,
  "question": "What are your hours?",
  "answer": "Monday to Saturday, 10 AM to 7 PM",
  "created_at": "2024-01-15T10:30:00Z"
}
```

**Error Response**:
```json
{
  "error": "ValidationError",
  "message": "Question is required",
  "details": {}
}
```

---

## Voice Agent Architecture

### LiveKit Integration

**Connection Flow**:
```
1. Agent Worker connects to LiveKit server
2. Waits for room assignment
3. Connects to room (auto_subscribe=AudioOnly)
4. Waits for customer participant
5. Creates AgentSession with Gemini
6. Starts conversation loop
```

### Agent Session

**Components**:
- **Agent**: Instructions and tools
- **LLM**: Google Gemini Realtime Model
- **Tools**: Knowledge search, escalation
- **Monitor**: Background supervisor answer polling

### Agent Instructions

**Dynamic Generation**:
```
1. Load business configuration (YAML)
2. Build prompt from config:
   - Business name, hours, services
   - Policies and guidelines
   - Agent personality
   - Escalation instructions
3. Inject into agent
```

### Tool System

**Knowledge Search Tool**:
- Input: Customer question
- Process: Search knowledge base
- Output: Formatted answer or "not found"

**Escalation Tool**:
- Input: Customer question, customer ID
- Process: Create help request, notify supervisor
- Output: Escalation confirmation

### Supervisor Monitoring

**Background Task**:
```python
async def monitor_supervisor_answers(context, session):
    while True:
        # Poll database for resolved requests
        resolved = await check_for_resolutions(context.customer_id)
        
        if resolved:
            # Deliver answer to customer
            session.generate_reply(answer=resolved.answer)
            
            # Optional: Auto-learn to knowledge base
            await learn_to_kb(resolved.question, resolved.answer)
        
        await asyncio.sleep(2)  # Poll every 2 seconds
```

---

## Frontend Architecture

### Next.js App Router

**File-based Routing**:
- `app/page.tsx` ? `/`
- `app/login/page.tsx` ? `/login`
- `app/knowledge-base/page.tsx` ? `/knowledge-base`

### Component Structure

**Layout System**:
```
app/layout.tsx (Root layout)
  ??? components/conditional-layout.tsx
       ??? Public routes (no layout)
       ??? Protected routes
            ??? components/app-layout.tsx
                 ??? components/sidebar.tsx
                 ??? components/top-nav.tsx
                 ??? components/dashboard-header.tsx
```

**State Management**:
- React Context for authentication
- React Hook Form for form state
- Server components for data fetching

### API Client

**Centralized API Calls** (`lib/api.ts`):
```typescript
class APIClient {
  async getKnowledgeEntries() {
    return this.get('/api/v1/knowledge');
  }
  
  async createRequest(question: string) {
    return this.post('/api/v1/requests', { question });
  }
}
```

### Authentication Guard

**Route Protection** (`components/auth-guard.tsx`):
```typescript
// Wraps protected routes
// Redirects to login if not authenticated
// Shows loading state during auth check
```

---

## Security Architecture

### Authentication

**JWT Token Flow**:
```
1. User submits credentials
2. Server validates credentials
3. Generate JWT access token (30 min expiry)
4. Generate refresh token (7 day expiry)
5. Store refresh token in Redis
6. Return tokens to client
7. Client stores access token
8. Include in subsequent requests
```

### Password Security

**Hashing**:
- Algorithm: bcrypt
- Rounds: 12 (configurable)
- Salt: Automatic per password

### Authorization

**Role-Based Access Control**:
- **Admin**: Full system access
- **Supervisor**: Limited access (own requests)

**Implementation**:
```python
@router.get("/users")
async def list_users(
    current_user: User = Depends(get_current_admin)
):
    # Only admins can access
```

### Input Validation

**Pydantic Models**:
- Request validation
- Type checking
- Automatic error messages

**Example**:
```python
class KnowledgeBaseCreate(BaseModel):
    question: str = Field(..., min_length=3, max_length=500)
    answer: str = Field(..., min_length=10)
```

### SQL Injection Prevention

- SQLAlchemy ORM (parameterized queries)
- No raw SQL strings
- Input sanitization

### CORS Configuration

- Configurable origins
- Credential support
- Method restrictions

---

## Scalability & Performance

### Horizontal Scaling

**API Layer**:
- Multiple FastAPI instances
- Load balancer (Nginx/HAProxy)
- Stateless design (JWT tokens)

**Database**:
- Read replicas for queries
- Connection pooling
- Write optimization

### Caching Strategy

**Redis Cache**:
- Knowledge base entries (1 hour TTL)
- Search results (5 minutes TTL)
- User sessions
- Refresh tokens

**Cache Invalidation**:
- Pattern-based deletion (`knowledge_base:*`)
- Event-driven invalidation

### Performance Optimizations

**Database**:
- Indexes on frequently queried columns
- Query optimization
- Connection pooling

**API**:
- Async operations
- Response caching
- Pagination

**Voice Agent**:
- Connection pooling
- Efficient polling intervals
- Background task optimization

---

## Deployment Architecture

### Docker Compose Structure

```yaml
services:
  postgres:     # Database
  redis:        # Cache
  api:          # FastAPI backend
  agent:        # Voice agent service
  celery:       # Background tasks
```

### Environment Configuration

**Development**:
- Local PostgreSQL and Redis
- Debug mode enabled
- Hot reload

**Production**:
- Production database
- Redis cluster
- Process management (systemd/supervisor)
- Monitoring and logging

### Container Strategy

**Multi-stage Dockerfiles**:
- Build stage: Install dependencies
- Runtime stage: Minimal image

**Benefits**:
- Smaller images
- Security (fewer layers)
- Faster deployments

### Health Checks

**Endpoints**:
- `/health` - Application health
- Database connectivity checks
- Redis connectivity checks

---

## Conclusion

FrontDesk AI is built on solid architectural principles:

? **Clean Architecture** - Clear separation of concerns
? **Scalable Design** - Horizontal scaling support
? **Security First** - Authentication, authorization, validation
? **Production Ready** - Error handling, logging, monitoring
? **Maintainable** - SOLID principles, design patterns
? **Testable** - Dependency injection, repository pattern

The system is designed to handle growth from small deployments to enterprise-scale operations while maintaining code quality and developer productivity.
