#!/usr/bin/env python3
"""
Startup script for the FastAPI backend server
"""
import subprocess
import sys
import os

def main():
    # Change to backend directory
    backend_dir = os.path.join(os.path.dirname(__file__), 'backend')
    os.chdir(backend_dir)
    
    # Install requirements if needed
    print("Installing Python dependencies...")
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', '../requirements.txt'])
    
    # Start the FastAPI server
    print("Starting FastAPI server on http://localhost:8000")
    subprocess.run([sys.executable, 'main.py'])

if __name__ == "__main__":
    main()
