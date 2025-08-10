// Chat hook with WebSocket support

import { useState, useCallback, useRef, useEffect } from 'react';
import { ChatState, ConversationMessage, WebSocketMessage } from '../types';
import { WebSocketService, chatAPI } from '../services/api';

export const useChat = (isAuthenticated: boolean) => {
  const [chatState, setChatState] = useState<ChatState>({
    messages: [],
    conversationId: null,
    isTyping: false,
    isConnected: false,
    error: null,
  });

  const wsRef = useRef<WebSocketService | null>(null);

  const handleWebSocketMessage = useCallback((message: WebSocketMessage) => {
    switch (message.type) {
      case 'connected':
        setChatState(prev => ({ ...prev, isConnected: true, error: null }));
        break;
        
      case 'chat_response':
        setChatState(prev => ({
          ...prev,
          messages: message.data.conversation_history || prev.messages,
          conversationId: message.data.conversation_id || prev.conversationId,
          isTyping: false,
          error: message.data.success ? null : message.data.message,
        }));
        break;
        
      case 'typing':
        setChatState(prev => ({ ...prev, isTyping: message.data.typing }));
        break;
        
      case 'error':
        setChatState(prev => ({
          ...prev,
          error: message.data.message,
          isTyping: false,
        }));
        break;
        
      default:
        console.log('Unknown message type:', message.type);
    }
  }, []);

  const handleWebSocketConnect = useCallback(() => {
    setChatState(prev => ({ ...prev, isConnected: true, error: null }));
  }, []);

  const handleWebSocketDisconnect = useCallback(() => {
    setChatState(prev => ({ ...prev, isConnected: false }));
  }, []);

  const handleWebSocketError = useCallback((error: Event) => {
    setChatState(prev => ({
      ...prev,
      isConnected: false,
      error: 'Connection error occurred',
    }));
  }, []);

  const connectWebSocket = useCallback(() => {
    if (wsRef.current?.isConnected()) {
      return;
    }

    wsRef.current = new WebSocketService(
      'user-' + Date.now(),
      handleWebSocketMessage,
      handleWebSocketConnect,
      handleWebSocketDisconnect,
      handleWebSocketError
    );

    wsRef.current.connect();
  }, [handleWebSocketMessage, handleWebSocketConnect, handleWebSocketDisconnect, handleWebSocketError]);

  const disconnectWebSocket = useCallback(() => {
    if (wsRef.current) {
      wsRef.current.disconnect();
      wsRef.current = null;
    }
  }, []);

  const sendMessage = useCallback(async (message: string, useWebSocket: boolean = true) => {
    if (!message.trim()) return;

    const userMessage: ConversationMessage = {
      role: 'user',
      content: message.trim(),
      timestamp: new Date().toISOString(),
    };

    // Add user message immediately and set typing to true
    setChatState(prev => ({
      ...prev,
      messages: [...prev.messages, userMessage],
      isTyping: true,
      error: null,
    }));

    try {
      if (useWebSocket && wsRef.current?.isConnected()) {
        // Send via WebSocket
        wsRef.current.sendMessage({
          type: 'chat_message',
          data: {
            message: message.trim(),
            conversation_history: chatState.messages,
            conversation_id: chatState.conversationId,
          },
        });
      } else {
        // Fallback to REST API
        const response = await chatAPI.sendMessage({
          message: message.trim(),
          conversation_history: chatState.messages,
          conversation_id: chatState.conversationId || undefined,
        });

        setChatState(prev => ({
          ...prev,
          messages: response.conversation_history,
          conversationId: response.conversation_id,
          isTyping: false,
          error: response.success ? null : response.message,
        }));
      }
    } catch (error) {
      setChatState(prev => ({
        ...prev,
        isTyping: false,
        error: 'Failed to send message',
      }));
    }
  }, [chatState.messages, chatState.conversationId]);

  const clearConversation = useCallback(async () => {
    try {
      if (chatState.conversationId) {
        await chatAPI.clearConversation(chatState.conversationId);
      }
      setChatState({
        messages: [],
        conversationId: null,
        isTyping: false,
        isConnected: chatState.isConnected,
        error: null,
      });
    } catch (error) {
      setChatState(prev => ({
        ...prev,
        error: 'Failed to clear conversation',
      }));
    }
  }, [chatState.conversationId, chatState.isConnected]);

  const clearError = useCallback(() => {
    setChatState(prev => ({ ...prev, error: null }));
  }, []);

  // Connect WebSocket on mount
  useEffect(() => {
    console.log('useEffect for WebSocket connection triggered');
    if (isAuthenticated) {
      console.log('User is authenticated, connecting WebSocket...');
      connectWebSocket();
    } else {
      console.log('User is not authenticated, skipping WebSocket connection');
    }

    return () => {
      console.log('useEffect cleanup: disconnecting WebSocket');
      disconnectWebSocket();
    };
  }, [isAuthenticated, connectWebSocket, disconnectWebSocket]);

  return {
    ...chatState,
    sendMessage,
    clearConversation,
    clearError,
    connectWebSocket,
    disconnectWebSocket,
  };
};