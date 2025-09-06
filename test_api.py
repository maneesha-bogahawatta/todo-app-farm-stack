#!/usr/bin/env python3
"""
Simple test script to verify the API endpoints work correctly
"""
import requests
import json
import time

API_BASE_URL = "http://localhost:8000"

def test_api():
    print("Testing Todo API...")
    
    # Test health check
    try:
        response = requests.get(f"{API_BASE_URL}/")
        print(f"✓ Health check: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"✗ Health check failed: {e}")
        return
    
    # Test create todo
    try:
        todo_data = {
            "title": "Test Todo",
            "description": "This is a test todo",
            "completed": False
        }
        response = requests.post(f"{API_BASE_URL}/todos", json=todo_data)
        print(f"✓ Create todo: {response.status_code}")
        todo = response.json()
        todo_id = todo["id"]
    except Exception as e:
        print(f"✗ Create todo failed: {e}")
        return
    
    # Test get todos
    try:
        response = requests.get(f"{API_BASE_URL}/todos")
        print(f"✓ Get todos: {response.status_code} - {len(response.json())} todos")
    except Exception as e:
        print(f"✗ Get todos failed: {e}")
    
    # Test update todo
    try:
        update_data = {"completed": True}
        response = requests.put(f"{API_BASE_URL}/todos/{todo_id}", json=update_data)
        print(f"✓ Update todo: {response.status_code}")
    except Exception as e:
        print(f"✗ Update todo failed: {e}")
    
    # Test delete todo
    try:
        response = requests.delete(f"{API_BASE_URL}/todos/{todo_id}")
        print(f"✓ Delete todo: {response.status_code}")
    except Exception as e:
        print(f"✗ Delete todo failed: {e}")
    
    print("API test completed!")

if __name__ == "__main__":
    print("Make sure the FastAPI server is running on http://localhost:8000")
    print("Press Enter to start testing...")
    input()
    test_api()
