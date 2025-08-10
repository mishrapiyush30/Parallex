// Connection status indicator component

import React from 'react';
import { Wifi, WifiOff, AlertTriangle } from 'lucide-react';

interface ConnectionStatusProps {
  isConnected: boolean;
  isAuthenticated: boolean;
}

export const ConnectionStatus: React.FC<ConnectionStatusProps> = ({ 
  isConnected, 
  isAuthenticated 
}) => {
  const getStatusConfig = () => {
    if (!isAuthenticated) {
      return {
        color: 'text-amber-600',
        bgColor: 'bg-amber-50/80',
        borderColor: 'border-amber-200/50',
        icon: <AlertTriangle className="w-4 h-4" />,
        text: 'Not authenticated'
      };
    }
    
    if (isConnected) {
      return {
        color: 'text-green-600',
        bgColor: 'bg-green-50/80',
        borderColor: 'border-green-200/50',
        icon: <Wifi className="w-4 h-4" />,
        text: 'Connected'
      };
    }
    
    return {
      color: 'text-red-600',
      bgColor: 'bg-red-50/80',
      borderColor: 'border-red-200/50',
      icon: <WifiOff className="w-4 h-4" />,
      text: 'Disconnected'
    };
  };

  const config = getStatusConfig();

  return (
    <div className={`status-indicator ${config.color} ${config.bgColor} ${config.borderColor} backdrop-blur-sm`}>
      {config.icon}
      <span className="font-medium">{config.text}</span>
      
      {isConnected && (
        <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
      )}
    </div>
  );
};