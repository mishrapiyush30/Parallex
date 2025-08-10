#!/usr/bin/env python3
"""Start the backend server."""

import os
import sys
import subprocess
from pathlib import Path

def main():
    """Start the backend server."""
    # Change to backend directory
    backend_dir = Path(__file__).parent / "backend"
    os.chdir(backend_dir)
    
    # Check if virtual environment exists
    venv_path = backend_dir / ".venv"
    if not venv_path.exists():
        print("Creating virtual environment...")
        subprocess.run([sys.executable, "-m", "venv", ".venv"])
    
    # Determine python executable path
    if sys.platform == "win32":
        python_exe = venv_path / "Scripts" / "python.exe"
        pip_exe = venv_path / "Scripts" / "pip.exe"
    else:
        python_exe = venv_path / "bin" / "python"
        pip_exe = venv_path / "bin" / "pip"
    
    # Install requirements
    print("Installing requirements...")
    subprocess.run([str(pip_exe), "install", "-r", "requirements.txt"])
    
    # Copy environment file if it doesn't exist
    env_file = backend_dir / ".env"
    env_example = backend_dir / "env.example"
    if not env_file.exists() and env_example.exists():
        print("Copying environment example file...")
        with open(env_example) as f:
            content = f.read()
        with open(env_file, "w") as f:
            f.write(content)
        print("Please edit .env file with your API keys!")
    
    # Start the server
    print("Starting backend server...")
    subprocess.run([str(python_exe), "main.py"])

if __name__ == "__main__":
    main()