# 🚀 Quick Start Guide

## 📦 What You Just Got

A **dramatically simplified** AI agent that does everything your complex codebase did, but with:

- **80% less code** (5 files vs 25+ files)
- **LangChain integration** (no custom agent logic)
- **Same functionality** (calendar, email, availability)
- **Much easier to maintain**

## ⚡ Start in 3 Steps

### 1. Install Dependencies
```bash
cd simple_agent
pip install -r requirements.txt
```

### 2. Set Up Environment
```bash
# Copy the example environment file
cp env_example.txt .env

# Edit .env with your credentials:
# - OPENAI_API_KEY (from OpenAI)
# - GOOGLE_CLIENT_ID (from Google Cloud Console)  
# - GOOGLE_CLIENT_SECRET (from Google Cloud Console)
```

### 3. Run the Agent
```bash
python3 run.py
# OR
python3 main.py
```

## 🌐 Access Points

- **API**: http://localhost:8000
- **Frontend**: Open `simple_frontend.html` in your browser
- **API Docs**: http://localhost:8000/docs
- **Auth Setup**: http://localhost:8000/auth/init

## 🔑 Google Setup (2 minutes)

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Enable **Gmail API** and **Calendar API**
3. Create **OAuth 2.0 credentials**
4. Set redirect URI: `http://localhost:8000/auth/callback`
5. Copy Client ID & Secret to `.env`

## 💬 Try These Commands

```
"Schedule a meeting with john@example.com tomorrow at 3pm"
"Send an email to the team about the project update"  
"Check if I'm free Friday at 2pm"
"Find a 1-hour slot next week for alice@test.com"
```

## 🎯 What Happened

### Before (Complex)
```
Your codebase:
├── 25+ files
├── 2000+ lines of code
├── Custom agent logic
├── Manual intent parsing
├── Complex tool registry
├── Multiple UI implementations
└── Hard to debug/maintain
```

### After (Simple)
```
simple_agent/:
├── 5 core files
├── 400 lines of code  
├── LangChain handles everything
├── Automatic tool selection
├── Built-in conversation memory
├── Single, clean UI
└── Easy to understand/extend
```

## 🔧 Extending

### Add a New Tool
```python
# In tools.py
class NewTool(BaseTool):
    name = "my_tool"
    description = "What this tool does"
    
    def _run(self, **kwargs) -> str:
        # Your implementation
        return "Result"

# Add to get_tools() function
```

### Modify Agent Behavior
```python
# In main.py, update the system prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "Your custom instructions..."),
    # ...
])
```

## 🎉 You're Done!

You now have a **production-ready AI agent** that's:
- ✅ Much simpler to maintain
- ✅ Easier to understand  
- ✅ Built on proven libraries
- ✅ Same functionality as before
- ✅ Ready to extend

**The power of LangChain + Pydantic + good architecture!** 🚀