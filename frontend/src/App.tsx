import React from 'react';
import { ChatContainer } from './components/ChatContainer';
import { useAuth } from './hooks/useAuth';
import { useChat } from './hooks/useChat';
import './styles/index.css';

function App() {
  const { isAuthenticated } = useAuth();
  const chatHook = useChat(isAuthenticated);

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-25 via-gray-50 to-gray-100 flex flex-col relative overflow-hidden">
      {/* Enhanced background pattern */}
      <div className="absolute inset-0 opacity-5">
        <div className="absolute inset-0" style={{
          backgroundImage: `radial-gradient(circle at 25% 25%, rgb(59, 130, 246) 2px, transparent 2px), radial-gradient(circle at 75% 75%, rgb(139, 92, 246) 2px, transparent 2px)`,
          backgroundSize: '60px 60px'
        }} />
      </div>
      
      {/* Animated floating particles */}
      <div className="absolute inset-0 pointer-events-none">
        <div className="floating-particle top-20 left-10 w-2 h-2 bg-accent-purple rounded-full" style={{ animationDelay: '0s' }} />
        <div className="floating-particle top-40 right-20 w-3 h-3 bg-accent-pink rounded-full" style={{ animationDelay: '2s' }} />
        <div className="floating-particle top-60 left-1/4 w-2 h-2 bg-accent-orange rounded-full" style={{ animationDelay: '4s' }} />
        <div className="floating-particle top-80 right-1/3 w-2 h-2 bg-accent-emerald rounded-full" style={{ animationDelay: '1s' }} />
        <div className="floating-particle top-32 left-1/2 w-3 h-3 bg-accent-cyan rounded-full" style={{ animationDelay: '3s' }} />
        <div className="floating-particle top-96 left-20 w-2 h-2 bg-primary-500 rounded-full" style={{ animationDelay: '5s' }} />
      </div>
      
      {/* Additional background layers for depth */}
      <div className="absolute inset-0 opacity-10">
        <div className="absolute top-0 left-0 w-full h-64 bg-gradient-to-b from-primary-500/20 to-transparent" />
        <div className="absolute bottom-0 right-0 w-full h-64 bg-gradient-to-t from-accent-purple/20 to-transparent" />
      </div>
      
      <div className="relative z-10 flex flex-col min-h-screen">
        <main className="flex-1">
          <ChatContainer isAuthenticated={isAuthenticated} />
        </main>
      </div>
    </div>
  );
}

export default App;