// Enhanced typing indicator component with flowing animation

import React from 'react';
import { Bot } from 'lucide-react';

export const TypingIndicator: React.FC = () => {
  return (
    <div className="flex items-start space-x-3 mb-4">
      <div className="flex-shrink-0 w-8 h-8 bg-primary-500 rounded-full flex items-center justify-center">
        <Bot className="w-4 h-4 text-white" />
      </div>
      
      <div className="flex-1">
        <div className="bg-gray-100 text-gray-900 px-4 py-3 rounded-lg inline-block">
          <div className="flex items-center space-x-3">
            <div className="w-4 h-4 border-2 border-primary-500 border-t-transparent rounded-full animate-spin"></div>
            <span className="text-sm font-medium">AI is thinking...</span>
          </div>
        </div>
      </div>
    </div>
  );
};