"""
Database models and initialization
"""
import sqlite3
from datetime import datetime
from pathlib import Path

DB_PATH = Path("data/analytics.db")

def init_db():
    """Initialize the database with required tables"""
    DB_PATH.parent.mkdir(exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # PageViews table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS page_views (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            site_id TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            page_url TEXT NOT NULL,
            page_title TEXT,
            referrer TEXT,
            user_agent TEXT,
            ip_hash TEXT,
            country TEXT,
            city TEXT,
            device_type TEXT,
            browser TEXT,
            os TEXT,
            screen_width INTEGER,
            screen_height INTEGER,
            session_id TEXT,
            is_unique_visitor BOOLEAN DEFAULT 0
        )
    """)

    # Events table for custom tracking
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            site_id TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            event_name TEXT NOT NULL,
            event_data TEXT,
            page_url TEXT,
            session_id TEXT
        )
    """)

    # Sessions table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            site_id TEXT NOT NULL,
            session_id TEXT UNIQUE NOT NULL,
            start_time DATETIME DEFAULT CURRENT_TIMESTAMP,
            last_activity DATETIME DEFAULT CURRENT_TIMESTAMP,
            page_count INTEGER DEFAULT 1,
            duration INTEGER DEFAULT 0
        )
    """)

    # Create indexes for better query performance
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_page_views_site_timestamp ON page_views(site_id, timestamp)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_page_views_session ON page_views(session_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_events_site_timestamp ON events(site_id, timestamp)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_sessions_site ON sessions(site_id)")

    conn.commit()
    conn.close()

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn
