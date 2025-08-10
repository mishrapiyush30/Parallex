// Chat input component with modern styling, multi-line support, and loading states

import React, { useState, KeyboardEvent, useRef, useEffect } from 'react';
import { Send } from 'lucide-react';

interface ChatInputProps {
  onSendMessage: (message: string) => void;
  disabled?: boolean;
  placeholder?: string;
  isProcessing?: boolean;
}

export const ChatInput: React.FC<ChatInputProps> = ({
  onSendMessage,
  disabled = false,
  placeholder = "What can I help you with today?",
  isProcessing = false
}) => {
  const [message, setMessage] = useState('');
  const textareaRef = useRef<HTMLTextAreaElement>(null);

  useEffect(() => {
    if (textareaRef.current) {
      textareaRef.current.style.height = 'auto';
      textareaRef.current.style.height = `${textareaRef.current.scrollHeight}px`;
    }
  }, [message]);

  const handleSend = () => {
    if (message.trim() && !disabled && !isProcessing) {
      onSendMessage(message.trim());
      setMessage('');
      if (textareaRef.current) {
        textareaRef.current.style.height = 'auto';
      }
    }
  };

  const handleKeyPress = (e: KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  const isInputDisabled = disabled || isProcessing;

  return (
    <div className="flex items-end space-x-4">
      <div className="flex-1 relative">
        <textarea
          ref={textareaRef}
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          onKeyPress={handleKeyPress}
          placeholder={isProcessing ? "Parallex is processing..." : placeholder}
          disabled={isInputDisabled}
          rows={1}
          className="input resize-none overflow-hidden min-h-[48px] max-h-32 disabled:bg-gray-100/50 disabled:cursor-not-allowed"
          style={{ minHeight: '48px' }}
        />
      </div>
      <button
        onClick={handleSend}
        disabled={isInputDisabled || !message.trim()}
        className={`px-5 py-3 rounded-2xl focus:ring-2 focus:ring-offset-2 transition-all duration-300 shadow-lg flex-shrink-0 ${
          isProcessing
            ? 'bg-gray-300 cursor-not-allowed'
            : 'bg-gradient-to-r from-primary-500 to-primary-600 hover:from-primary-600 hover:to-primary-700 hover:shadow-xl hover:scale-105'
        } ${
          !message.trim() || isInputDisabled
            ? 'from-gray-300 to-gray-400 cursor-not-allowed hover:scale-100'
            : 'text-white'
        }`}
      >
        {isProcessing ? (
          <div className="flex items-center space-x-2">
            <div className="w-5 h-5 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
            <span className="text-sm font-medium">Processing...</span>
          </div>
        ) : (
          <Send className="w-5 h-5" />
        )}
      </button>
    </div>
  );
};