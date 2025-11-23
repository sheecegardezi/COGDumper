"""
Basic tests for WebTraffic Monitor
"""
import pytest
from fastapi.testclient import TestClient
import sys
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent.parent / "backend"))

from app.main import app

client = TestClient(app)


def test_root_endpoint():
    """Test the root endpoint returns successfully"""
    response = client.get("/")
    assert response.status_code == 200
    assert "WebTraffic Monitor" in response.text


def test_health_check():
    """Test the health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "version": "1.0.0"}


def test_track_pageview():
    """Test tracking a page view"""
    pageview_data = {
        "site_id": "test-site",
        "page_url": "https://example.com/test",
        "page_title": "Test Page",
        "referrer": "https://google.com",
        "screen_width": 1920,
        "screen_height": 1080,
        "session_id": "test-session-123"
    }

    response = client.post("/api/v1/track/pageview", json=pageview_data)
    assert response.status_code == 200
    assert response.json()["status"] == "success"


def test_track_event():
    """Test tracking a custom event"""
    event_data = {
        "site_id": "test-site",
        "event_name": "button_click",
        "event_data": '{"button": "signup"}',
        "page_url": "https://example.com/test",
        "session_id": "test-session-123"
    }

    response = client.post("/api/v1/track/event", json=event_data)
    assert response.status_code == 200
    assert response.json()["status"] == "success"


def test_get_stats():
    """Test getting analytics stats"""
    response = client.get("/api/v1/stats/test-site?days=7")
    assert response.status_code == 200
    data = response.json()
    assert "total_views" in data
    assert "unique_visitors" in data
    assert "total_sessions" in data


def test_realtime_stats():
    """Test getting real-time stats"""
    response = client.get("/api/v1/realtime/test-site")
    assert response.status_code == 200
    data = response.json()
    assert "active_visitors" in data
    assert "recent_views" in data


def test_missing_site_id_pageview():
    """Test that pageview tracking fails without site_id"""
    invalid_data = {
        "page_url": "https://example.com/test"
    }

    response = client.post("/api/v1/track/pageview", json=invalid_data)
    assert response.status_code == 422  # Validation error
