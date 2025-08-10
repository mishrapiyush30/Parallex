# AI Agent - Email & Calendar Assistant

A modern full-stack AI assistant for email and calendar management, built with React frontend and FastAPI backend.

## 🎯 Features

- **Modern Chat Interface**: Beautiful React-based chat UI with blue gradient theme
- **Real-time Communication**: WebSocket support for instant messaging
- **Google Integration**: OAuth authentication with Gmail and Calendar APIs
- **Email Management**: Send emails with custom content
- **Calendar Scheduling**: Create meetings and check availability
- **Responsive Design**: Mobile-friendly interface with modern styling

## 🏗️ Architecture

### Backend (FastAPI)
```
backend/
├── app/
│   ├── api/           # API routes (auth, chat, tools)
│   ├── core/          # Configuration and dependencies
│   ├── models/        # Data models and schemas
│   ├── services/      # Business logic (auth, LLM, tools)
│   └── utils/         # Utility functions
├── tokens/            # OAuth token storage
└── main.py           # Application entry point
```

### Frontend (React + TypeScript)
```
frontend/
├── src/
│   ├── components/    # React components
│   ├── hooks/         # Custom React hooks
│   ├── services/      # API services
│   ├── styles/        # CSS styles
│   └── types/         # TypeScript definitions
└── public/           # Static assets
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- OpenAI API key
- Google OAuth credentials

### 1. Clone and Setup
```bash
git clone <repository>
cd simple_agent
```

### 2. Configure Environment Variables

#### Backend (.env)
```bash
cp backend/env.example backend/.env
```
Edit `backend/.env`:
```env
OPENAI_API_KEY=your_openai_api_key_here
GOOGLE_CLIENT_ID=your_google_client_id_here
GOOGLE_CLIENT_SECRET=your_google_client_secret_here
```

#### Frontend (.env)
```bash
cp frontend/env.example frontend/.env
```

### 3. Start Development Environment

#### Option A: Start Both Servers (Recommended)
```bash
python3 start_dev.py
```

#### Option B: Start Separately
```bash
# Terminal 1: Backend
python3 start_backend.py

# Terminal 2: Frontend
python3 start_frontend.py
```

### 4. Access the Application
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

## 🔧 Development

### Backend Development
```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### Frontend Development
```bash
cd frontend
npm install
npm start
```

## 📚 API Endpoints

### Authentication
- `GET /api/v1/auth/status` - Check authentication status
- `GET /api/v1/auth/init` - Initialize Google OAuth
- `GET /api/v1/auth/callback` - OAuth callback
- `POST /api/v1/auth/logout` - Logout

### Chat
- `POST /api/v1/chat/message` - Send chat message
- `WS /api/v1/chat/ws/{user_id}` - WebSocket connection
- `GET /api/v1/chat/conversations/{id}` - Get conversation
- `DELETE /api/v1/chat/conversations/{id}` - Clear conversation

### Tools
- `POST /api/v1/tools/calendar` - Create calendar event
- `POST /api/v1/tools/email` - Send email
- `POST /api/v1/tools/availability` - Check availability
- `GET /api/v1/tools/available` - List available tools

## 🎨 Design System

### Color Scheme
- **Primary**: Blue gradient (#4F46E5 to #3B82F6)
- **Accent**: Neutral grays for text and borders
- **Semantic**: Success (green), Warning (yellow), Error (red)

### Typography
- **Font**: System font stack for optimal performance
- **Sizes**: Responsive scale with proper hierarchy
- **Weight**: 400 (normal) to 600 (semibold)

### Components
- **Cards**: Rounded corners with subtle shadows
- **Buttons**: Gradient primary, outlined secondary
- **Inputs**: Clean borders with focus states
- **Chat**: Bubble-style messages with avatars

## 🔒 Security Features

- **OAuth 2.0**: Secure Google authentication
- **CORS**: Configured for cross-origin requests
- **Environment Variables**: Sensitive data protection
- **Token Management**: Secure credential storage

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 📦 Deployment

### Backend (Production)
```bash
# Install dependencies
pip install -r backend/requirements.txt

# Run with Gunicorn
gunicorn backend.app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

### Frontend (Production)
```bash
# Build for production
cd frontend
npm run build

# Serve with static server
npx serve -s build -l 3000
```

### Docker (Optional)
```bash
# Backend
docker build -t ai-agent-backend ./backend
docker run -p 8000:8000 ai-agent-backend

# Frontend
docker build -t ai-agent-frontend ./frontend
docker run -p 3000:3000 ai-agent-frontend
```

## 🔄 Migration from Legacy

The original `simple_agent` files have been restructured:
- `main.py` → `backend/app/main.py` (modularized)
- `auth.py` → `backend/app/services/auth_service.py`
- `tools.py` → `backend/app/services/tools_service.py`
- `schemas.py` → `backend/app/models/schemas.py`
- `simple_frontend.html` → `frontend/src/` (React components)

Legacy files are preserved for reference but not used by the new system.

## 🐛 Troubleshooting

### Common Issues

1. **Google Auth Error**: Ensure OAuth credentials are correctly configured
2. **OpenAI API Error**: Check API key and rate limits
3. **CORS Issues**: Verify CORS origins in backend config
4. **WebSocket Connection Failed**: Check firewall and proxy settings

### Debug Mode
```bash
# Enable debug logging
export DEBUG=True
python3 start_dev.py
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- OpenAI for GPT-4 API
- Google for Calendar and Gmail APIs
- LangChain for agent framework
- FastAPI and React communities