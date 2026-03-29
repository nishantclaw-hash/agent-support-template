#!/usr/bin/env python3
"""
Test suite for Customer Support Agent
"""

import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health():
    """Test health check"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_list_agents():
    """Test agent listing"""
    response = client.get("/agents")
    assert response.status_code == 200
    assert "agents" in response.json()

def test_process_task():
    """Test task processing"""
    response = client.post("/process", json={
        "input": "test input",
        "agent": "classifier"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"
    assert data["agent"] == "classifier"

def test_process_invalid_agent():
    """Test error handling for invalid agent"""
    response = client.post("/process", json={
        "input": "test",
        "agent": "nonexistent"
    })
    assert response.status_code == 404

def test_batch_process():
    """Test batch processing"""
    response = client.post("/batch", json=[
        {"input": "task 1", "agent": "classifier"},
        {"input": "task 2", "agent": "classifier"}
    ])
    assert response.status_code == 200
    assert len(response.json()) == 2

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
