"""Chat API routes with WebSocket support."""

import json
from typing import Dict, List
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, HTTPException

from ..models.schemas import AgentRequest, AgentResponse, WebSocketMessage, ConversationMessage
from ..services.llm_service import LLMService

router = APIRouter()

# Initialize LLM service lazily
def get_llm_service():
    if not hasattr(get_llm_service, "_instance"):
        get_llm_service._instance = LLMService()
    return get_llm_service._instance


class ConnectionManager:
    """Manage WebSocket connections."""
    
    def __init__(self):
        self.active_connections: List[WebSocket] = []
        self.user_connections: Dict[str, WebSocket] = {}
    
    async def connect(self, websocket: WebSocket, user_id: str = "anonymous"):
        """Connect a new WebSocket."""
        await websocket.accept()
        self.active_connections.append(websocket)
        self.user_connections[user_id] = websocket
        
        # Send connection confirmation
        await websocket.send_text(json.dumps({
            "type": "connected",
            "data": {"message": "Connected to AI Agent"}
        }))
    
    def disconnect(self, websocket: WebSocket, user_id: str = "anonymous"):
        """Disconnect a WebSocket."""
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        if user_id in self.user_connections:
            del self.user_connections[user_id]
    
    async def send_personal_message(self, message: str, user_id: str):
        """Send a message to a specific user."""
        if user_id in self.user_connections:
            await self.user_connections[user_id].send_text(message)
    
    async def broadcast(self, message: str):
        """Broadcast a message to all connected users."""
        for connection in self.active_connections:
            try:
                await connection.send_text(message)
            except:
                # Remove failed connections
                self.active_connections.remove(connection)


manager = ConnectionManager()


@router.post("/message", response_model=AgentResponse)
def chat_message(request: AgentRequest) -> AgentResponse:
    """Process a chat message (REST endpoint)."""
    try:
        response = get_llm_service().process_message(request)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Chat processing failed: {str(e)}")


@router.get("/conversations/{conversation_id}")
def get_conversation(conversation_id: str):
    """Get conversation history."""
    try:
        history = get_llm_service().get_conversation_history(conversation_id)
        return {"conversation_id": conversation_id, "messages": history}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get conversation: {str(e)}")


@router.delete("/conversations/{conversation_id}")
def clear_conversation(conversation_id: str):
    """Clear conversation history."""
    try:
        success = get_llm_service().clear_conversation(conversation_id)
        if success:
            return {"message": "Conversation cleared successfully"}
        else:
            raise HTTPException(status_code=404, detail="Conversation not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to clear conversation: {str(e)}")


@router.websocket("/ws/{user_id}")
async def websocket_endpoint(websocket: WebSocket, user_id: str):
    """WebSocket endpoint for real-time chat."""
    await manager.connect(websocket, user_id)
    
    try:
        while True:
            # Receive message from client
            data = await websocket.receive_text()
            message_data = json.loads(data)
            
            # Process different message types
            if message_data.get("type") == "chat_message":
                # Create agent request
                request = AgentRequest(
                    message=message_data["data"]["message"],
                    conversation_history=message_data["data"].get("conversation_history", []),
                    conversation_id=message_data["data"].get("conversation_id")
                )
                
                # Send typing indicator
                await websocket.send_text(json.dumps({
                    "type": "typing",
                    "data": {"typing": True}
                }))
                
                try:
                    # Process with LLM
                    response = get_llm_service().process_message(request)
                    
                    # Send response back
                    await websocket.send_text(json.dumps({
                        "type": "chat_response",
                        "data": {
                            "success": response.success,
                            "message": response.message,
                            "conversation_id": response.conversation_id,
                            "conversation_history": [msg.model_dump(mode='json') for msg in response.conversation_history]
                        }
                    }))
                    
                except Exception as e:
                    await websocket.send_text(json.dumps({
                        "type": "error",
                        "data": {"message": f"Error processing message: {str(e)}"}
                    }))
                
                finally:
                    # Stop typing indicator
                    await websocket.send_text(json.dumps({
                        "type": "typing",
                        "data": {"typing": False}
                    }))
            
            elif message_data.get("type") == "ping":
                # Respond to ping
                await websocket.send_text(json.dumps({
                    "type": "pong",
                    "data": {"timestamp": message_data["data"].get("timestamp")}
                }))
                
    except WebSocketDisconnect:
        manager.disconnect(websocket, user_id)
    except Exception as e:
        print(f"WebSocket error: {e}")
        manager.disconnect(websocket, user_id)