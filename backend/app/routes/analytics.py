"""
Analytics API endpoints
"""
from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import JSONResponse
import hashlib
import json
from datetime import datetime, timedelta
from user_agents import parse

from app.models.database import get_db
from app.models.schemas import PageViewCreate, EventCreate, PageViewResponse
from app.utils.geo import get_location_from_ip

router = APIRouter()

def hash_ip(ip: str) -> str:
    """Hash IP address for privacy"""
    return hashlib.sha256(ip.encode()).hexdigest()[:16]

def parse_user_agent(ua_string: str) -> dict:
    """Parse user agent string"""
    user_agent = parse(ua_string)
    return {
        "browser": user_agent.browser.family,
        "os": user_agent.os.family,
        "device_type": "mobile" if user_agent.is_mobile else "tablet" if user_agent.is_tablet else "desktop"
    }

@router.post("/track/pageview", response_model=PageViewResponse)
async def track_pageview(pageview: PageViewCreate, request: Request):
    """Track a page view"""
    try:
        # Get client info
        client_ip = request.client.host
        ip_hash = hash_ip(client_ip)
        user_agent_string = request.headers.get("user-agent", "")
        ua_info = parse_user_agent(user_agent_string)

        # Get location (basic implementation)
        location = get_location_from_ip(client_ip)

        # Check if unique visitor (simple implementation - check last 24h)
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT COUNT(*) as count FROM page_views
            WHERE ip_hash = ? AND site_id = ?
            AND timestamp > datetime('now', '-24 hours')
        """, (ip_hash, pageview.site_id))

        is_unique = cursor.fetchone()[0] == 0

        # Insert page view
        cursor.execute("""
            INSERT INTO page_views (
                site_id, page_url, page_title, referrer, user_agent,
                ip_hash, country, city, device_type, browser, os,
                screen_width, screen_height, session_id, is_unique_visitor
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            pageview.site_id,
            pageview.page_url,
            pageview.page_title,
            pageview.referrer,
            user_agent_string,
            ip_hash,
            location.get("country"),
            location.get("city"),
            ua_info["device_type"],
            ua_info["browser"],
            ua_info["os"],
            pageview.screen_width,
            pageview.screen_height,
            pageview.session_id,
            is_unique
        ))

        # Update or create session
        if pageview.session_id:
            cursor.execute("""
                INSERT INTO sessions (site_id, session_id, page_count)
                VALUES (?, ?, 1)
                ON CONFLICT(session_id) DO UPDATE SET
                    last_activity = CURRENT_TIMESTAMP,
                    page_count = page_count + 1
            """, (pageview.site_id, pageview.session_id))

        conn.commit()
        conn.close()

        return PageViewResponse(
            status="success",
            message="Page view tracked",
            session_id=pageview.session_id
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/track/event", response_model=PageViewResponse)
async def track_event(event: EventCreate):
    """Track a custom event"""
    try:
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO events (site_id, event_name, event_data, page_url, session_id)
            VALUES (?, ?, ?, ?, ?)
        """, (
            event.site_id,
            event.event_name,
            event.event_data,
            event.page_url,
            event.session_id
        ))

        conn.commit()
        conn.close()

        return PageViewResponse(status="success", message="Event tracked")

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/stats/{site_id}")
async def get_stats(
    site_id: str,
    days: int = 7,
    start_date: str = None,
    end_date: str = None
):
    """Get analytics statistics for a site"""
    try:
        conn = get_db()
        cursor = conn.cursor()

        # Determine date range
        if start_date and end_date:
            date_filter = f"timestamp BETWEEN '{start_date}' AND '{end_date}'"
        else:
            date_filter = f"timestamp > datetime('now', '-{days} days')"

        # Total page views
        cursor.execute(f"""
            SELECT COUNT(*) as total_views
            FROM page_views
            WHERE site_id = ? AND {date_filter}
        """, (site_id,))
        total_views = cursor.fetchone()[0]

        # Unique visitors
        cursor.execute(f"""
            SELECT COUNT(DISTINCT ip_hash) as unique_visitors
            FROM page_views
            WHERE site_id = ? AND {date_filter}
        """, (site_id,))
        unique_visitors = cursor.fetchone()[0]

        # Total sessions
        cursor.execute(f"""
            SELECT COUNT(*) as total_sessions
            FROM sessions
            WHERE site_id = ? AND start_time > datetime('now', '-{days} days')
        """, (site_id,))
        total_sessions = cursor.fetchone()[0]

        # Average session duration
        cursor.execute(f"""
            SELECT AVG(duration) as avg_duration
            FROM sessions
            WHERE site_id = ? AND start_time > datetime('now', '-{days} days')
        """, (site_id,))
        avg_duration = cursor.fetchone()[0] or 0

        # Top pages
        cursor.execute(f"""
            SELECT page_url, page_title, COUNT(*) as views
            FROM page_views
            WHERE site_id = ? AND {date_filter}
            GROUP BY page_url
            ORDER BY views DESC
            LIMIT 10
        """, (site_id,))
        top_pages = [dict(row) for row in cursor.fetchall()]

        # Top referrers
        cursor.execute(f"""
            SELECT referrer, COUNT(*) as count
            FROM page_views
            WHERE site_id = ? AND {date_filter} AND referrer IS NOT NULL AND referrer != ''
            GROUP BY referrer
            ORDER BY count DESC
            LIMIT 10
        """, (site_id,))
        top_referrers = [dict(row) for row in cursor.fetchall()]

        # Device breakdown
        cursor.execute(f"""
            SELECT device_type, COUNT(*) as count
            FROM page_views
            WHERE site_id = ? AND {date_filter}
            GROUP BY device_type
        """, (site_id,))
        devices = {row[0]: row[1] for row in cursor.fetchall()}

        # Browser breakdown
        cursor.execute(f"""
            SELECT browser, COUNT(*) as count
            FROM page_views
            WHERE site_id = ? AND {date_filter}
            GROUP BY browser
            ORDER BY count DESC
            LIMIT 5
        """, (site_id,))
        browsers = {row[0]: row[1] for row in cursor.fetchall()}

        # Page views over time (daily)
        cursor.execute(f"""
            SELECT DATE(timestamp) as date, COUNT(*) as views
            FROM page_views
            WHERE site_id = ? AND {date_filter}
            GROUP BY DATE(timestamp)
            ORDER BY date
        """, (site_id,))
        views_over_time = [dict(row) for row in cursor.fetchall()]

        conn.close()

        return {
            "site_id": site_id,
            "period": {"days": days, "start_date": start_date, "end_date": end_date},
            "total_views": total_views,
            "unique_visitors": unique_visitors,
            "total_sessions": total_sessions,
            "avg_session_duration": round(avg_duration, 2),
            "top_pages": top_pages,
            "top_referrers": top_referrers,
            "devices": devices,
            "browsers": browsers,
            "views_over_time": views_over_time
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/realtime/{site_id}")
async def get_realtime_stats(site_id: str):
    """Get real-time statistics (last 5 minutes)"""
    try:
        conn = get_db()
        cursor = conn.cursor()

        # Active visitors (viewed in last 5 minutes)
        cursor.execute("""
            SELECT COUNT(DISTINCT session_id) as active_visitors
            FROM page_views
            WHERE site_id = ? AND timestamp > datetime('now', '-5 minutes')
        """, (site_id,))
        active_visitors = cursor.fetchone()[0]

        # Recent page views
        cursor.execute("""
            SELECT page_url, page_title, timestamp, country, device_type, browser
            FROM page_views
            WHERE site_id = ? AND timestamp > datetime('now', '-30 minutes')
            ORDER BY timestamp DESC
            LIMIT 20
        """, (site_id,))
        recent_views = [dict(row) for row in cursor.fetchall()]

        conn.close()

        return {
            "site_id": site_id,
            "active_visitors": active_visitors,
            "recent_views": recent_views,
            "last_updated": datetime.now().isoformat()
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
