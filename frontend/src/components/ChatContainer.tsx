// Main chat container component

import React, { useEffect, useRef, useState } from 'react';
import { ChatMessage } from './ChatMessage';
import { TypingIndicator } from './TypingIndicator';
import { ChatInput } from './ChatInput';
import { useChat } from '../hooks/useChat';
import { useAuth } from '../hooks/useAuth';
import { Mail, Calendar, Clock, Trash2 } from 'lucide-react';

interface ChatContainerProps {
  isAuthenticated: boolean;
}

export const ChatContainer: React.FC<ChatContainerProps> = ({ isAuthenticated }) => {
  const {
    messages,
    isTyping,
    isConnected,
    error,
    sendMessage,
    clearConversation,
    clearError,
  } = useChat(isAuthenticated);
  
  const { login } = useAuth();
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isTyping]);

  const handleSendMessage = (message: string) => {
    if (isAuthenticated) {
      sendMessage(message);
    }
  };

  const handleClearChat = async () => {
    await clearConversation();
  };

  return (
    <div className="flex flex-col h-screen">
      {/* Enhanced Header with Clear Chat Button */}
      <div className="px-6 py-4 border-b border-gray-200/50 bg-white/80 backdrop-blur-sm">
        <div className="flex items-center justify-between">
          {/* Left side - App title */}
          <div className="flex items-center space-x-3">
            <div className="w-8 h-8 bg-gradient-to-r from-primary-500 to-primary-600 rounded-lg flex items-center justify-center">
              <Mail className="w-5 h-5 text-white" />
            </div>
            <div className="flex items-center space-x-2">
              <h1 className="text-xl font-semibold text-gray-900">Parallex</h1>
            </div>
          </div>
          
          {/* Right side - Status and Clear Chat */}
          <div className="flex items-center space-x-4">
            {/* Connection Status */}
            <div className="text-sm text-gray-600">
              {isConnected ? (
                <span className="flex items-center space-x-2">
                  <span className="w-2 h-2 bg-green-500 rounded-full"></span>
                  <span>Connected</span>
                </span>
              ) : (
                <span className="flex items-center space-x-2">
                  <span className="w-2 h-2 bg-red-500 rounded-full"></span>
                  <span>Disconnected</span>
                </span>
              )}
            </div>
            
            {/* Clear Chat Button - Only show when there are messages */}
            {messages.length > 0 && (
              <button
                onClick={handleClearChat}
                className="inline-flex items-center space-x-2 px-4 py-2 bg-red-50 hover:bg-red-100 text-red-600 hover:text-red-700 border border-red-200 hover:border-red-300 rounded-lg transition-all duration-300 hover:scale-105 font-medium"
              >
                <Trash2 className="w-4 h-4" />
                <span>Clear Chat</span>
              </button>
            )}
            
            {/* Auth Button */}
            {!isAuthenticated && (
              <button
                onClick={login}
                className="inline-flex items-center space-x-2 px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600 transition-colors duration-300 font-medium"
              >
                <span>Connect</span>
              </button>
            )}
          </div>
        </div>
      </div>

      {/* Error banner */}
      {error && (
        <div className="mx-4 mb-6">
          <div className="bg-red-100 text-red-800 px-6 py-3 rounded-2xl flex items-center justify-between">
            <span className="flex items-center space-x-2">
              <span>⚠️</span>
              <span>{error}</span>
            </span>
            <button
              onClick={clearError}
              className="text-red-600 hover:text-red-800 transition-colors duration-300 hover:scale-110"
            >
              ×
            </button>
          </div>
        </div>
      )}

      {/* Messages area */}
      <div className="flex-1 overflow-y-auto px-4">
        {messages.length === 0 && !isTyping && (
          <div className="flex flex-col items-center justify-center h-full text-center max-w-5xl mx-auto">
            {/* Hero Section */}
            <div className="mb-16 animate-fade-in">
              <div className="mb-8">
                <Mail className="w-24 h-24 text-gray-400 mx-auto" />
              </div>
              <h3 className="text-4xl font-bold bg-gradient-to-r from-gray-900 via-gray-800 to-gray-700 bg-clip-text text-transparent mb-6">
                Welcome to Parallex
              </h3>
              <p className="text-xl text-gray-500 max-w-2xl mx-auto leading-relaxed">
                Your intelligent email assistant
              </p>
            </div>
            
            {/* Features Grid */}
            {isAuthenticated && (
              <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mb-16 w-full max-w-5xl animate-slide-up">
                <div className="feature-card group">
                  <div className="w-16 h-16 accent-icon-purple rounded-2xl flex items-center justify-center mx-auto mb-6 shadow-lg group-hover:shadow-xl transition-all duration-300 group-hover:scale-110">
                    <Mail className="w-8 h-8 text-white" />
                  </div>
                  <h4 className="text-xl font-semibold text-gray-900 mb-3 group-hover:text-accent-purple transition-colors duration-300">
                    Send Emails
                  </h4>
                  <p className="text-gray-500 text-base leading-relaxed">
                    Draft and send professional emails with intelligent assistance.
                  </p>
                </div>
                
                <div className="feature-card group">
                  <div className="w-16 h-16 accent-icon-emerald rounded-2xl flex items-center justify-center mx-auto mb-6 shadow-lg group-hover:shadow-xl transition-all duration-300 group-hover:scale-110">
                    <Calendar className="w-8 h-8 text-white" />
                  </div>
                  <h4 className="text-xl font-semibold text-gray-900 mb-3 group-hover:text-accent-emerald transition-colors duration-300">
                    Schedule Events
                  </h4>
                  <p className="text-gray-500 text-base leading-relaxed">
                    Book meetings and manage your calendar efficiently.
                  </p>
                </div>
                
                <div className="feature-card group">
                  <div className="w-16 h-16 accent-icon-cyan rounded-2xl flex items-center justify-center mx-auto mb-6 shadow-lg group-hover:shadow-xl transition-all duration-300 group-hover:scale-110">
                    <Clock className="w-8 h-8 text-white" />
                  </div>
                  <h4 className="text-xl font-semibold text-gray-900 mb-3 group-hover:text-accent-emerald transition-colors duration-300">
                    Check Availability
                  </h4>
                  <p className="text-gray-500 text-base leading-relaxed">
                    View open time slots and optimize your schedule.
                  </p>
                </div>
              </div>
            )}
          </div>
        )}

        {messages.map((message, index) => (
          <ChatMessage
            key={index}
            message={message}
            isLatest={index === messages.length - 1}
          />
        ))}

        {isTyping && <TypingIndicator />}
        <div ref={messagesEndRef} />
      </div>

      {/* Input area - positioned at bottom */}
      <div className="mx-4 mb-6 mt-auto">
        <div className="p-4">
          <ChatInput
            onSendMessage={handleSendMessage}
            disabled={!isAuthenticated || !isConnected}
            isProcessing={isTyping}
            placeholder={
              !isAuthenticated
                ? "Please authenticate to start chatting..."
                : !isConnected
                ? "Connecting..."
                : "What can I help you with today?"
            }
          />
        </div>
      </div>
    </div>
  );
};