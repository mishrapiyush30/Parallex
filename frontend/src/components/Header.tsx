import React from 'react';
import { Mail, Calendar } from 'lucide-react';
import { AuthButton } from './AuthButton';
import { ConnectionStatus } from './ConnectionStatus';

interface HeaderProps {
  isAuthenticated: boolean;
  isLoading: boolean;
  isConnected: boolean;
  onLogin: () => void;
  onLogout: () => void;
}

export const Header: React.FC<HeaderProps> = ({
  isAuthenticated,
  isLoading,
  isConnected,
  onLogin,
  onLogout,
}) => {
  return (
    <header className="sticky top-0 z-50 mx-4 mt-4 mb-6">
      <div className="px-6 py-4">
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-4">
            <div className="w-12 h-12 bg-gradient-to-br from-blue-500 to-blue-600 rounded-2xl flex items-center justify-center shadow-lg hover:shadow-xl transition-all duration-300 hover:scale-105 group">
              <span className="text-white font-bold text-lg">AI</span>
            </div>
            <div>
              <h1 className="text-2xl font-bold text-gray-800">
                Parallex
              </h1>
              <div className="flex items-center space-x-4 text-sm text-gray-500">
                <div className="flex items-center space-x-2 hover:text-accent-purple transition-colors duration-300 group">
                  <Mail className="w-4 h-4 group-hover:scale-110 transition-transform duration-300" />
                </div>
                <div className="flex items-center space-x-2 hover:text-accent-emerald transition-colors duration-300 group">
                  <Calendar className="w-4 h-4 group-hover:scale-110 transition-transform duration-300" />
                </div>
              </div>
            </div>
          </div>
          
          <div className="flex items-center space-x-4">
            <ConnectionStatus 
              isConnected={isConnected} 
              isAuthenticated={isAuthenticated} 
            />
            <AuthButton
              isAuthenticated={isAuthenticated}
              isLoading={isLoading}
              onLogin={onLogin}
              onLogout={onLogout}
            />
          </div>
        </div>
      </div>
    </header>
  );
}; 