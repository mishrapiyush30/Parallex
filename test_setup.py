#!/usr/bin/env python3
"""
Test script to verify the AI Agent Orchestration System v2.0 setup.
This script tests the modular architecture and verifies all components work.
"""

import sys
import os
from pathlib import Path

def test_backend_structure():
    """Test if backend has proper modular structure."""
    print("🔍 Testing Backend Structure...")
    
    backend_dir = Path("backend")
    required_dirs = [
        "api/routes",
        "core", 
        "integrations",
        "models",
        "storage",
        "utils"
    ]
    
    for dir_path in required_dirs:
        full_path = backend_dir / dir_path
        if full_path.exists():
            print(f"  ✅ {dir_path}")
        else:
            print(f"  ❌ {dir_path}")
            return False
    
    return True

def test_frontend_structure():
    """Test if frontend has proper modular structure."""
    print("\n🔍 Testing Frontend Structure...")
    
    frontend_dir = Path("frontend")
    required_dirs = [
        "src/components",
        "src/hooks",
        "src/services", 
        "src/types"
    ]
    
    for dir_path in required_dirs:
        full_path = frontend_dir / dir_path
        if full_path.exists():
            print(f"  ✅ {dir_path}")
        else:
            print(f"  ❌ {dir_path}")
            return False
    
    return True

def test_backend_imports():
    """Test if backend imports work correctly."""
    print("\n🔍 Testing Backend Imports...")
    
    # Add backend to path
    backend_path = Path("backend").absolute()
    sys.path.insert(0, str(backend_path))
    
    try:
        # Test main imports
        import main
        print("  ✅ main.py")
        
        # Test core imports
        from core.agent_service import AgentService
        print("  ✅ core.agent_service")
        
        from core.intent_parser import IntentParser  
        print("  ✅ core.intent_parser")
        
        from core.execution_engine import ExecutionEngine
        print("  ✅ core.execution_engine")
        
        # Test integration imports
        from integrations.google_service import GoogleService
        print("  ✅ integrations.google_service")
        
        from integrations.tool_registry import ToolRegistry
        print("  ✅ integrations.tool_registry")
        
        # Test model imports
        from models.schemas import AgentRequest, AgentResponse
        print("  ✅ models.schemas")
        
        # Test storage imports
        from storage.database import init_db
        print("  ✅ storage.database")
        
        return True
        
    except Exception as e:
        print(f"  ❌ Import error: {e}")
        return False

def test_fastapi_app():
    """Test if FastAPI app can be created."""
    print("\n🔍 Testing FastAPI App Creation...")
    
    try:
        # Add backend to path
        backend_path = Path("backend").absolute()
        sys.path.insert(0, str(backend_path))
        
        from main import app
        print("  ✅ FastAPI app created successfully")
        
        # Test if routes are registered
        routes = [route.path for route in app.routes]
        expected_routes = ["/", "/health", "/api/auth/google/init", "/api/agent/route_and_execute"]
        
        for route in expected_routes:
            if any(route in r for r in routes):
                print(f"  ✅ Route: {route}")
            else:
                print(f"  ❌ Route: {route}")
                return False
        
        return True
        
    except Exception as e:
        print(f"  ❌ FastAPI app error: {e}")
        return False

def test_configuration():
    """Test configuration files."""
    print("\n🔍 Testing Configuration...")
    
    files_to_check = [
        "backend/requirements.txt",
        "frontend/package.json", 
        "README.md",
        "backend/.env"
    ]
    
    for file_path in files_to_check:
        if Path(file_path).exists():
            print(f"  ✅ {file_path}")
        else:
            print(f"  ❌ {file_path}")
            if file_path == "backend/.env":
                print("    ℹ️  Create .env file with your API keys")
    
    return True

def main():
    """Run all tests."""
    print("🚀 AI Agent Orchestration System v2.0 - Setup Test")
    print("=" * 60)
    
    tests = [
        test_backend_structure,
        test_frontend_structure, 
        test_backend_imports,
        test_fastapi_app,
        test_configuration
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"  ❌ Test failed: {e}")
            results.append(False)
    
    print("\n" + "=" * 60)
    print("📊 Test Results:")
    print(f"  ✅ Passed: {sum(results)}/{len(results)}")
    print(f"  ❌ Failed: {len(results) - sum(results)}/{len(results)}")
    
    if all(results):
        print("\n🎉 All tests passed! Your system is ready.")
        print("\n🚀 Quick Start:")
        print("  1. Backend: cd backend && source .venv/bin/activate && python main.py")
        print("  2. Frontend: cd frontend && npm start")
        print("  3. Open: http://localhost:3000")
    else:
        print("\n⚠️  Some tests failed. Please check the errors above.")
    
    return all(results)

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)