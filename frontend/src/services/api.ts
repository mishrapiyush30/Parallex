// API service for communicating with the backend

import axios from 'axios';
import { AgentRequest, AgentResponse, AuthStatus } from '../types';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';
const API_V1 = `${API_BASE_URL}/api/v1`;

// Create axios instance with default config
const api = axios.create({
  baseURL: API_V1,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Auth API
export const authAPI = {
  getStatus: async (): Promise<AuthStatus> => {
    const response = await api.get('/auth/status');
    return response.data;
  },

  initAuth: (): string => {
    return `${API_V1}/auth/init`;
  },

  logout: async () => {
    const response = await api.post('/auth/logout');
    return response.data;
  },
};

// Chat API
export const chatAPI = {
  sendMessage: async (request: AgentRequest): Promise<AgentResponse> => {
    const response = await api.post('/chat/message', request);
    return response.data;
  },

  getConversation: async (conversationId: string) => {
    const response = await api.get(`/chat/conversations/${conversationId}`);
    return response.data;
  },

  clearConversation: async (conversationId: string) => {
    const response = await api.delete(`/chat/conversations/${conversationId}`);
    return response.data;
  },
};

// Tools API
export const toolsAPI = {
  createCalendarEvent: async (data: {
    title: string;
    start_time: string;
    end_time: string;
    attendees?: string[];
    description?: string;
    location?: string;
  }) => {
    const response = await api.post('/tools/calendar', data);
    return response.data;
  },

  sendEmail: async (data: {
    to: string[];
    subject: string;
    body: string;
    cc?: string[];
  }) => {
    const response = await api.post('/tools/email', data);
    return response.data;
  },

  checkAvailability: async (data: {
    start_time: string;
    end_time: string;
    attendees?: string[];
  }) => {
    const response = await api.post('/tools/availability', data);
    return response.data;
  },

  getAvailableTools: async () => {
    const response = await api.get('/tools/available');
    return response.data;
  },
};

// WebSocket service
export class WebSocketService {
  private ws: WebSocket | null = null;
  private url: string;
  private onMessage: (message: any) => void;
  private onConnect: () => void;
  private onDisconnect: () => void;
  private onError: (error: Event) => void;

  constructor(
    userId: string = 'anonymous',
    onMessage: (message: any) => void,
    onConnect: () => void,
    onDisconnect: () => void,
    onError: (error: Event) => void
  ) {
    this.url = `${API_BASE_URL.replace('http', 'ws')}/api/v1/chat/ws/${userId}`;
    this.onMessage = onMessage;
    this.onConnect = onConnect;
    this.onDisconnect = onDisconnect;
    this.onError = onError;
  }

  connect() {
    try {
      this.ws = new WebSocket(this.url);

      this.ws.onopen = () => {
        console.log('WebSocket connected');
        this.onConnect();
      };

      this.ws.onmessage = (event) => {
        try {
          const message = JSON.parse(event.data);
          this.onMessage(message);
        } catch (error) {
          console.error('Error parsing WebSocket message:', error);
        }
      };

      this.ws.onclose = () => {
        console.log('WebSocket disconnected');
        this.onDisconnect();
      };

      this.ws.onerror = (error) => {
        console.error('WebSocket error:', error);
        this.onError(error);
      };
    } catch (error) {
      console.error('Error creating WebSocket:', error);
      this.onError(error as Event);
    }
  }

  disconnect() {
    if (this.ws) {
      this.ws.close();
      this.ws = null;
    }
  }

  sendMessage(message: any) {
    if (this.ws && this.ws.readyState === WebSocket.OPEN) {
      this.ws.send(JSON.stringify(message));
    } else {
      console.error('WebSocket is not connected');
    }
  }

  isConnected(): boolean {
    return this.ws?.readyState === WebSocket.OPEN;
  }
}

export default api;