// Type definitions for the AI Agent frontend

export interface ConversationMessage {
  role: 'user' | 'assistant';
  content: string;
  timestamp?: string;
}

export interface AgentRequest {
  message: string;
  conversation_history: ConversationMessage[];
  conversation_id?: string;
}

export interface AgentResponse {
  success: boolean;
  message: string;
  data?: Record<string, any>;
  conversation_history: ConversationMessage[];
  conversation_id: string;
}

export interface AuthStatus {
  authenticated: boolean;
  message: string;
}

export interface WebSocketMessage {
  type: 'connected' | 'chat_response' | 'typing' | 'error' | 'pong';
  data: Record<string, any>;
  conversation_id?: string;
}

export interface ChatState {
  messages: ConversationMessage[];
  conversationId: string | null;
  isTyping: boolean;
  isConnected: boolean;
  error: string | null;
}

export interface AuthState {
  isAuthenticated: boolean;
  isLoading: boolean;
  error: string | null;
}