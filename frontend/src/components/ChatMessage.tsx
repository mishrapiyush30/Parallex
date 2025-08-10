// Chat message component with modern styling and clean success messages

import React from 'react';
import { ConversationMessage } from '../types';
import { formatDistanceToNow } from 'date-fns';
import { Bot, User, CheckCircle, Mail, Calendar, ExternalLink } from 'lucide-react';

interface ChatMessageProps {
  message: ConversationMessage;
  isLatest?: boolean;
}

export const ChatMessage: React.FC<ChatMessageProps> = ({ message, isLatest = false }) => {
  const isUser = message.role === 'user';
  const timestamp = message.timestamp ? new Date(message.timestamp) : new Date();

  // Function to detect URLs and convert them to clickable links
  const renderContentWithLinks = (content: string): React.ReactNode => {
    // URL regex pattern to match various URL formats
    const urlRegex = /(https?:\/\/[^\s]+)/g;
    
    if (!urlRegex.test(content)) {
      return content;
    }

    const parts = content.split(urlRegex);
    return parts.map((part, index) => {
      if (urlRegex.test(part)) {
        // Extract domain for display text
        let displayText = 'link';
        try {
          const url = new URL(part);
          if (url.hostname.includes('google.com') && url.pathname.includes('/calendar/')) {
            displayText = 'Google Calendar';
          } else if (url.hostname.includes('outlook.com') || url.hostname.includes('office.com')) {
            displayText = 'Outlook Calendar';
          } else if (url.hostname.includes('calendar') || url.hostname.includes('cal')) {
            displayText = 'Calendar';
          } else if (url.hostname.includes('meet.google.com')) {
            displayText = 'Google Meet';
          } else if (url.hostname.includes('zoom.us')) {
            displayText = 'Zoom Meeting';
          } else if (url.hostname.includes('teams.microsoft.com')) {
            displayText = 'Microsoft Teams';
          }
        } catch (e) {
          // If URL parsing fails, just use 'link'
        }

        return (
          <a
            key={index}
            href={part}
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center space-x-1 text-blue-600 hover:text-blue-800 underline hover:no-underline transition-colors duration-200"
          >
            <span>{displayText}</span>
            <ExternalLink className="w-3 h-3" />
          </a>
        );
      }
      return part;
    });
  };

  // Function to format success messages to show only essential information
  const formatSuccessMessage = (content: string): { displayContent: string; icon: React.ReactNode; isSuccess: boolean } => {
    // Email success message
    if (content.includes('Email sent successfully') || content.includes('successfully sent your email')) {
      const emailMatch = content.match(/to ([^\s]+@[^\s]+)/);
      const subjectMatch = content.match(/subject "([^"]+)"/);
      const bodyMatch = content.match(/body "([^"]+)"/);
      
      if (emailMatch) {
        const email = emailMatch[1];
        const subject = subjectMatch ? subjectMatch[1] : '';
        const body = bodyMatch ? bodyMatch[1] : '';
        
        let displayContent = `Email sent to ${email}`;
        if (subject) displayContent += `\nSubject: ${subject}`;
        if (body) displayContent += `\nBody: ${body}`;
        
        return {
          displayContent,
          icon: <Mail className="w-4 h-4 text-green-600" />,
          isSuccess: true
        };
      }
    }
    
    // Calendar event success message
    if (content.includes('Calendar event created successfully')) {
      const titleMatch = content.match(/Event ID: ([^,]+)/);
      const linkMatch = content.match(/Link: ([^\s]+)/);
      
      if (titleMatch) {
        let displayContent = `Calendar event created successfully\nEvent ID: ${titleMatch[1]}`;
        if (linkMatch && linkMatch[1] !== 'N/A') {
          displayContent += `\nCalendar Link: ${linkMatch[1]}`;
        }
        
        return {
          displayContent,
          icon: <Calendar className="w-4 h-4 text-blue-600" />,
          isSuccess: true
        };
      }
    }
    
    // Generic success message
    if (content.includes('successfully') || content.includes('successful')) {
      return {
        displayContent: content,
        icon: <CheckCircle className="w-4 h-4 text-green-600" />,
        isSuccess: true
      };
    }
    
    // Default message (not a success message)
    return {
      displayContent: content,
      icon: null,
      isSuccess: false
    };
  };

  const { displayContent, icon, isSuccess } = formatSuccessMessage(message.content);

  return (
    <div className={`flex items-start space-x-3 mb-4 animate-slide-up ${isLatest ? 'animate-fade-in' : ''}`}>
      <div className={`flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center ${
        isUser ? 'bg-primary-600' : 'bg-gray-200'
      }`}>
        {isUser ? (
          <User className="w-4 h-4 text-white" />
        ) : (
          <Bot className="w-4 h-4 text-gray-600" />
        )}
      </div>
      
      <div className={`flex-1 min-w-0 ${
        isUser ? 'text-right' : 'text-left'
      }`}>
        <div className={`inline-block max-w-xs sm:max-w-md lg:max-w-lg xl:max-w-2xl px-4 py-2 rounded-lg ${
          isUser 
            ? 'bg-primary-600 text-white ml-auto' 
            : isSuccess 
              ? 'bg-green-50 border border-green-200 text-green-900' 
              : 'bg-gray-100 text-gray-900'
        }`}>
          {isSuccess && icon && (
            <div className="flex items-center space-x-2 mb-1">
              {icon}
              <span className="text-xs font-medium text-green-700">Success</span>
            </div>
          )}
          <div className="text-sm whitespace-pre-wrap break-words">
            {renderContentWithLinks(displayContent)}
          </div>
        </div>
        
        <div className={`text-xs text-gray-500 mt-1 ${
          isUser ? 'text-right' : 'text-left'
        }`}>
          {formatDistanceToNow(timestamp, { addSuffix: true })}
        </div>
      </div>
    </div>
  );
};