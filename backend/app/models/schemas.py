"""
Pydantic schemas for request/response validation
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class PageViewCreate(BaseModel):
    site_id: str = Field(..., description="Unique identifier for the website")
    page_url: str = Field(..., description="Current page URL")
    page_title: Optional[str] = Field(None, description="Page title")
    referrer: Optional[str] = Field(None, description="Referrer URL")
    screen_width: Optional[int] = Field(None, description="Screen width in pixels")
    screen_height: Optional[int] = Field(None, description="Screen height in pixels")
    session_id: Optional[str] = Field(None, description="Session identifier")

class EventCreate(BaseModel):
    site_id: str = Field(..., description="Unique identifier for the website")
    event_name: str = Field(..., description="Name of the event")
    event_data: Optional[str] = Field(None, description="Additional event data as JSON")
    page_url: Optional[str] = Field(None, description="Page URL where event occurred")
    session_id: Optional[str] = Field(None, description="Session identifier")

class AnalyticsStats(BaseModel):
    total_views: int
    unique_visitors: int
    total_sessions: int
    avg_session_duration: float
    top_pages: list
    top_referrers: list
    devices: dict
    browsers: dict

class PageViewResponse(BaseModel):
    status: str
    message: str
    session_id: Optional[str] = None
