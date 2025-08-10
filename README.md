# 🤖 AI Agent Orchestration System v2.0

A professional, modular full-stack application for intelligent scheduling and email automation through Google Calendar and Gmail APIs with LLM-powered natural language processing.

## 🏗️ **Clean Architecture Overview**

This system has been completely refactored into a clean, modular architecture following enterprise development practices:

```
AI-Agent-Orchestration-System/
├── backend/                   # Python FastAPI Backend
│   ├── api/                   # API Layer (routes, middleware)
│   │   └── routes/            # Route definitions
│   ├── core/                  # Business Logic Layer
│   │   ├── agent_service.py   # Main agent orchestration
│   │   ├── intent_parser.py   # LLM intent parsing
│   │   └── execution_engine.py # Tool execution
│   ├── integrations/          # External API integrations
│   │   ├── google_service.py  # Google OAuth & services
│   │   ├── google_tools.py    # Calendar & Gmail tools
│   │   └── tool_registry.py   # Tool execution with retries
│   ├── models/                # Data Models & Schemas
│   │   └── schemas.py         # Pydantic models
│   ├── storage/               # Database & Persistence
│   │   ├── database.py        # SQLAlchemy setup
│   │   └── repository.py      # Data access patterns
│   ├── utils/                 # Configuration & utilities
│   │   └── config.py          # Settings management
│   ├── main.py               # FastAPI entry point
│   └── requirements.txt      # Python dependencies
├── frontend/                  # React TypeScript Frontend
│   ├── src/
│   │   ├── components/        # React Components
│   │   │   ├── ChatInterface.tsx    # Main chat UI
│   │   │   ├── MessageBubble.tsx    # Message display
│   │   │   ├── MessageInput.tsx     # Input component
│   │   │   ├── AuthGuard.tsx        # Authentication
│   │   │   └── ToolLogs.tsx         # Debug logs
│   │   ├── hooks/             # Custom React hooks
│   │   │   ├── useAgent.ts          # Agent interactions
│   │   │   └── useAuth.ts           # Authentication
│   │   ├── services/          # API & business logic
│   │   │   └── api.ts               # Backend communication
│   │   ├── types/             # TypeScript definitions
│   │   │   └── agent.ts             # Type definitions
│   │   └── App.tsx           # Main application
│   └── package.json          # Frontend dependencies
└── README.md                 # This file
```

## ✨ **Key Features**

### 🤖 **AI Agent Capabilities**
- **Natural Language Processing**: Extract intents from conversational input
- **Multi-Step Orchestration**: Handle complex requests like "Schedule meeting then email confirmation"
- **Context Awareness**: Maintain conversation history and build understanding incrementally
- **Smart Data Normalization**: Handle LLM output variations and format mismatches

### 📅 **Google Calendar Integration**
- **Meeting Scheduling**: Create and update calendar events with attendees
- **Availability Checking**: Check free/busy status for specific times
- **Free Slot Finding**: Discover available time slots within date ranges
- **Working Hours Support**: Respect customizable working hours

### 📧 **Gmail Integration**
- **Email Sending**: Send emails through Gmail API
- **Idempotency**: Safe retry mechanisms prevent duplicate sends
- **Rich Formatting**: Support for CC, BCC, and rich text content

### 🔐 **Security & Authentication**
- **Google OAuth 2.0**: Secure API access with proper scopes
- **Request Validation**: Comprehensive input validation with Pydantic
- **CORS Configuration**: Secure cross-origin requests
- **Credential Management**: Secure token storage and refresh

### 🏗️ **Professional Architecture**
- **Layered Design**: Clean separation between API, business logic, and infrastructure
- **Modular Components**: Highly reusable and testable components
- **Error Handling**: Comprehensive error handling with detailed logging
- **Performance Optimized**: Async operations with connection pooling

## 🚀 **Quick Start**

### **Prerequisites**
- Python 3.11+
- Node.js 18+
- Google Cloud Project with Calendar and Gmail APIs enabled
- OpenAI API key

### **1. Backend Setup**

```bash
# Navigate to backend
cd backend

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your Google and OpenAI credentials

# Run backend
python3 main.py
# OR: uvicorn main:app --reload --port 8000
```

### **2. Frontend Setup**

```bash
# Navigate to frontend (new terminal)
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

### **3. Google OAuth Setup**

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create project and enable APIs:
   - Gmail API
   - Google Calendar API
3. Create OAuth 2.0 credentials:
   - Application type: Web application
   - Authorized redirect URIs: `http://localhost:8000/api/auth/google/callback`
4. Copy Client ID and Secret to `.env`

### **4. Access Application**

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/api/docs
- **Trace Viewer**: http://localhost:8000/api/trace

## 📋 **Usage Examples**

### **Natural Language Requests**

The system handles complex, multi-step requests:

```text
✅ "Schedule a meeting with john@example.com tomorrow at 3pm then email me confirmation"
✅ "Find my free slots next week, 60-minute blocks, between 10-6"
✅ "Check if I'm free Friday 2pm, if yes book with alice@test.com"
✅ "Send an email to the team about the project update"
```

### **API Endpoints**

```bash
# Health check
GET /health

# Authentication
GET /api/auth/google/init
GET /api/auth/status

# Main agent endpoint
POST /api/agent/route_and_execute
{
  "message": "Schedule meeting with john@example.com tomorrow 3pm",
  "conversation_history": [],
  "conversation_id": "conv-123"
}

# Direct tool access
POST /api/tools/schedule
POST /api/tools/email
POST /api/tools/availability
POST /api/tools/free_slots
```

## 🔧 **Configuration**

### **Environment Variables**

```bash
# OpenAI
OPENAI_API_KEY=sk-your-openai-api-key
MODEL=gpt-4

# Google OAuth
GOOGLE_CLIENT_ID=your-client-id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your-client-secret
OAUTH_REDIRECT=http://localhost:8000/api/auth/google/callback

# Application
APP_DOMAIN=local.inboxbot
TZ=America/New_York
DEBUG=false

# Database
DATABASE_URL=sqlite:///./data.db
```

## 🛠️ **Development**

### **Backend Development**

The backend follows clean architecture principles:

- **API Layer** (`backend/api/`): HTTP endpoints and middleware
- **Core Layer** (`backend/core/`): Business logic and agent orchestration
- **Integration Layer** (`backend/integrations/`): External services
- **Storage Layer** (`backend/storage/`): Database and persistence
- **Models Layer** (`backend/models/`): Data schemas and validation

Key files:
- `backend/core/agent_service.py`: Main AI agent logic
- `backend/core/intent_parser.py`: LLM intent parsing
- `backend/core/execution_engine.py`: Tool execution orchestration
- `backend/integrations/tool_registry.py`: Tool execution with retries
- `backend/utils/config.py`: Configuration management

### **Frontend Development**

The frontend uses modern React patterns:

- **Component-Based**: Modular, reusable components
- **TypeScript**: Full type safety
- **Custom Hooks**: Clean separation of concerns
- **Modern CSS**: Component-scoped styling

Key files:
- `frontend/src/components/ChatInterface.tsx`: Main chat interface
- `frontend/src/hooks/useAgent.ts`: Agent interaction logic
- `frontend/src/services/api.ts`: Backend communication
- `frontend/src/types/agent.ts`: TypeScript definitions

### **Adding New Features**

1. **New Tool Integration**:
   - Add tool implementation in `backend/integrations/`
   - Register in `ToolRegistry`
   - Update agent prompts if needed
   - Add API route

2. **Frontend Components**:
   - Create component in appropriate directory
   - Add TypeScript types
   - Follow existing patterns
   - Update parent components

## 🧪 **Testing**

### **Backend Testing**
```bash
cd backend

# Health check
curl http://localhost:8000/health

# Authentication status
curl http://localhost:8000/api/auth/status

# Simple agent query
curl -X POST http://localhost:8000/api/agent/route_and_execute \
  -H "Content-Type: application/json" \
  -d '{"message": "What can you do?", "conversation_history": []}'
```

### **Frontend Testing**
```bash
cd frontend

# Run test suite
npm test

# Build for production
npm run build

# Type checking
npm run type-check
```

## 📊 **Monitoring & Debugging**

### **Execution Tracing**
- All agent interactions are logged with correlation IDs
- Tool executions include detailed results and timing
- Database stores execution history for analysis
- Frontend displays tool logs in real-time

### **Error Handling**
- Graceful degradation for API failures
- Comprehensive error messages
- Retry mechanisms with exponential backoff
- User-friendly error display

## 🚀 **Production Deployment**

### **Backend**
- Use production ASGI server (gunicorn + uvicorn)
- Configure production database (PostgreSQL recommended)
- Set up reverse proxy (nginx)
- Enable SSL/TLS certificates
- Configure monitoring and logging

### **Frontend**
- Build optimized production bundle
- Deploy to CDN or static hosting
- Configure proper environment variables
- Enable gzip compression
- Set up analytics and monitoring

## 📈 **Performance & Scalability**

### **Backend Optimizations**
- Async FastAPI for high concurrency
- Connection pooling for external APIs
- Database query optimization
- Caching for frequently accessed data
- Background task processing

### **Frontend Optimizations**
- Code splitting and lazy loading
- Component memoization
- Optimized bundle sizes
- Progressive loading
- Responsive images

## 🔐 **Security Considerations**

- OAuth 2.0 for secure API access
- Input validation and sanitization
- CORS configuration
- Rate limiting (recommended for production)
- Secrets management
- Regular dependency updates

## 🎯 **What's New in v2.0**

### **✅ Completed Improvements**
- ✅ **Clean Modular Architecture**: Separated concerns with clear layers
- ✅ **Type Safety**: Full TypeScript implementation
- ✅ **Modern React Patterns**: Hooks, context, and modern CSS
- ✅ **Enhanced Error Handling**: Comprehensive error management
- ✅ **Better Documentation**: Clear setup and usage instructions
- ✅ **Performance Optimizations**: Async operations and caching
- ✅ **Security Hardening**: Proper authentication and validation

### **🔄 Migration Notes**
This is a complete rewrite maintaining backward compatibility for:
- API endpoints (same URLs and request/response formats)
- Google OAuth flow
- Database schema
- Core functionality (scheduling, email, availability)

### **🗑️ Cleaned Up**
- Removed debug files and temporary scripts
- Consolidated documentation
- Simplified configuration
- Streamlined dependencies

## 📚 **Documentation**

- **Backend API**: Available at `/api/docs` when running
- **Frontend Components**: Documented with TypeScript interfaces
- **Architecture Decisions**: Recorded in code comments
- **Setup Guides**: Detailed in this README

## 🤝 **Contributing**

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Follow existing code patterns and architecture
4. Add tests for new functionality
5. Update documentation as needed
6. Submit pull request

## 📄 **License**

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 **Acknowledgments**

- OpenAI for GPT-4 API
- Google for Calendar and Gmail APIs
- FastAPI and React communities
- All contributors and users

---

**Built with ❤️ for intelligent automation**