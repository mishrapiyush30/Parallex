"""Pydantic schemas for the API."""

from datetime import datetime
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, EmailStr, Field, ConfigDict


class Attendee(BaseModel):
    """Meeting attendee model."""
    email: EmailStr
    name: Optional[str] = None


class CalendarEvent(BaseModel):
    """Calendar event model."""
    title: str
    start_time: datetime
    end_time: datetime
    attendees: List[Attendee] = []
    description: Optional[str] = None
    location: Optional[str] = None


class EmailMessage(BaseModel):
    """Email message model."""
    to: List[EmailStr]
    subject: str
    body: str
    cc: List[EmailStr] = []
    bcc: List[EmailStr] = []


class AvailabilityCheck(BaseModel):
    """Availability check model."""
    start_time: datetime
    end_time: datetime
    attendees: List[EmailStr] = []


class ConversationMessage(BaseModel):
    """Chat conversation message."""
    model_config = ConfigDict(json_encoders={datetime: lambda v: v.isoformat() if v else None})
    
    role: str = Field(..., description="Either 'user' or 'assistant'")
    content: str
    timestamp: Optional[datetime] = Field(default_factory=datetime.now)


class AgentRequest(BaseModel):
    """Request to the agent."""
    message: str
    conversation_history: List[ConversationMessage] = []
    conversation_id: Optional[str] = None


class AgentResponse(BaseModel):
    """Response from the agent."""
    success: bool
    message: str
    data: Optional[Dict[str, Any]] = None
    conversation_history: List[ConversationMessage] = []
    conversation_id: str


class AuthStatus(BaseModel):
    """Authentication status response."""
    authenticated: bool
    message: str


class WebSocketMessage(BaseModel):
    """WebSocket message model."""
    type: str  # 'message', 'typing', 'connected', 'disconnected'
    data: Dict[str, Any]
    conversation_id: Optional[str] = None