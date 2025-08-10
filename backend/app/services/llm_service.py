"""LLM service for AI agent functionality."""

import os
import uuid
from datetime import datetime
from typing import Dict, List
from dotenv import load_dotenv

from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage

from ..models.schemas import ConversationMessage, AgentRequest, AgentResponse
from .tools_service import ToolsService

# Load environment variables
load_dotenv()


class LLMService:
    """Service for LLM operations."""
    
    def __init__(self):
        self.llm = ChatOpenAI(
            model="gpt-4",
            temperature=0,
            openai_api_key=os.getenv("OPENAI_API_KEY")
        )
        
        # Create agent prompt
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", """You are a helpful AI assistant that can schedule meetings, send emails, check calendar availability, and list existing meetings.

Current date and time: {current_time}
Default timezone: America/New_York

You have access to these tools:
- create_calendar_event: Create NEW calendar events and meetings
- list_meetings: List EXISTING meetings for a specific date
- check_availability: Check if a specific time slot is available (no conflicts)
- send_email: Send emails via Gmail

TOOL SELECTION RULES:
1. For "What are my meetings today/tomorrow?" → Use list_meetings tool
2. For "Am I free at 2 PM?" → Use check_availability tool  
3. For "Schedule a meeting" → Use create_calendar_event tool
4. For "Send an email" → Use send_email tool

CALENDAR RULES:
- When listing meetings, use list_meetings with the specific date
- When checking availability, use check_availability with start/end times
- Always show times in the user's local timezone (detected automatically)
- If asking about "tomorrow", use current date + 1 day
- Be consistent between meeting listings and availability checks

EMAIL RULES:
- Use EXACTLY the subject and body text provided by the user
- Do NOT modify, enhance, or auto-generate email content
- If the user doesn't provide a body, ask them for it
- If the user doesn't provide a subject, ask them for it

When scheduling meetings:
- Always use ISO format for dates/times (e.g., '2024-01-15T14:30:00')
- Include all attendee emails if provided
- Be specific about meeting details

When checking availability:
- Be precise about time ranges
- If conflicts exist, explain them clearly
- Suggest alternative times if appropriate
- Always confirm the timezone being used

Always confirm what you've done and provide relevant details like event links or message IDs."""),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad")
        ])
        
        # Initialize tools and agent
        self.tools_service = ToolsService()
        tools = self.tools_service.get_tools()
        self.agent = create_openai_tools_agent(self.llm, tools, self.prompt)
        self.agent_executor = AgentExecutor(agent=self.agent, tools=tools, verbose=True)
        
        # Store conversation history (in production, use a database)
        self.conversations: Dict[str, List[ConversationMessage]] = {}
    
    def process_message(self, request: AgentRequest) -> AgentResponse:
        """Process a chat message through the LLM agent."""
        try:
            # Generate conversation ID if not provided
            conversation_id = request.conversation_id or str(uuid.uuid4())
            
            # Get or create conversation history
            if conversation_id not in self.conversations:
                self.conversations[conversation_id] = []
            
            # Convert conversation history to LangChain format
            chat_history = []
            for msg in request.conversation_history:
                if msg.role == "user":
                    chat_history.append(HumanMessage(content=msg.content))
                elif msg.role == "assistant":
                    chat_history.append(AIMessage(content=msg.content))
            
            # Prepare input for agent
            current_time = datetime.now().isoformat()
            
            # Execute agent
            result = self.agent_executor.invoke({
                "input": request.message,
                "chat_history": chat_history,
                "current_time": current_time
            })
            
            # Update conversation history
            new_history = request.conversation_history + [
                ConversationMessage(role="user", content=request.message),
                ConversationMessage(role="assistant", content=result["output"])
            ]
            
            # Store conversation
            self.conversations[conversation_id] = new_history
            
            return AgentResponse(
                success=True,
                message=result["output"],
                conversation_history=new_history,
                conversation_id=conversation_id
            )
            
        except Exception as e:
            # Add error message to conversation history
            error_msg = f"I encountered an error: {str(e)}"
            new_history = request.conversation_history + [
                ConversationMessage(role="user", content=request.message),
                ConversationMessage(role="assistant", content=error_msg)
            ]
            
            return AgentResponse(
                success=False,
                message=error_msg,
                conversation_history=new_history,
                conversation_id=request.conversation_id or str(uuid.uuid4())
            )
    
    def get_conversation_history(self, conversation_id: str) -> List[ConversationMessage]:
        """Get conversation history by ID."""
        return self.conversations.get(conversation_id, [])
    
    def clear_conversation(self, conversation_id: str) -> bool:
        """Clear conversation history."""
        if conversation_id in self.conversations:
            del self.conversations[conversation_id]
            return True
        return False