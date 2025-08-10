#!/usr/bin/env python3
"""Start both backend and frontend in development mode."""

import os
import sys
import subprocess
import threading
import time
from pathlib import Path

def start_backend():
    """Start the backend server."""
    print("🚀 Starting backend server...")
    subprocess.run([sys.executable, "start_backend.py"])

def start_frontend():
    """Start the frontend development server."""
    print("🎨 Starting frontend development server...")
    time.sleep(3)  # Give backend time to start
    subprocess.run([sys.executable, "start_frontend.py"])

def main():
    """Start both servers."""
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    print("🔥 Starting AI Agent Development Environment")
    print("=" * 50)
    
    # Start backend in a separate thread
    backend_thread = threading.Thread(target=start_backend, daemon=True)
    backend_thread.start()
    
    # Start frontend in main thread
    try:
        start_frontend()
    except KeyboardInterrupt:
        print("\n🛑 Shutting down development servers...")
        sys.exit(0)

if __name__ == "__main__":
    main()