#!/usr/bin/env python3
"""Start the frontend development server."""

import os
import sys
import subprocess
from pathlib import Path

def main():
    """Start the frontend development server."""
    # Change to frontend directory
    frontend_dir = Path(__file__).parent / "frontend"
    os.chdir(frontend_dir)
    
    # Check if node_modules exists
    if not (frontend_dir / "node_modules").exists():
        print("Installing npm dependencies...")
        subprocess.run(["npm", "install"])
    
    # Copy environment file if it doesn't exist
    env_file = frontend_dir / ".env"
    env_example = frontend_dir / "env.example"
    if not env_file.exists() and env_example.exists():
        print("Copying environment example file...")
        with open(env_example) as f:
            content = f.read()
        with open(env_file, "w") as f:
            f.write(content)
    
    # Start the development server
    print("Starting frontend development server...")
    subprocess.run(["npm", "start"])

if __name__ == "__main__":
    main()