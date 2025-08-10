// Authentication hook

import { useState, useEffect } from 'react';
import { authAPI } from '../services/api';
import { AuthState } from '../types';

export const useAuth = () => {
  const [authState, setAuthState] = useState<AuthState>({
    isAuthenticated: false,
    isLoading: true,
    error: null,
  });

  const checkAuthStatus = async () => {
    try {
      setAuthState(prev => ({ ...prev, isLoading: true, error: null }));
      const status = await authAPI.getStatus();
      setAuthState({
        isAuthenticated: status.authenticated,
        isLoading: false,
        error: null,
      });
    } catch (error) {
      setAuthState({
        isAuthenticated: false,
        isLoading: false,
        error: 'Failed to check authentication status',
      });
    }
  };

  const login = () => {
    const authUrl = authAPI.initAuth();
    window.location.href = authUrl;
  };

  const logout = async () => {
    try {
      await authAPI.logout();
      setAuthState({
        isAuthenticated: false,
        isLoading: false,
        error: null,
      });
    } catch (error) {
      setAuthState(prev => ({
        ...prev,
        error: 'Failed to logout',
      }));
    }
  };

  useEffect(() => {
    checkAuthStatus();
  }, []);

  return {
    ...authState,
    login,
    logout,
    refreshStatus: checkAuthStatus,
  };
};