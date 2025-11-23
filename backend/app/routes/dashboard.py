"""
Dashboard routes for viewing analytics
"""
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, FileResponse
from pathlib import Path

router = APIRouter()

@router.get("/", response_class=HTMLResponse)
async def dashboard():
    """Serve the analytics dashboard"""
    dashboard_path = Path("frontend/dashboard/index.html")
    if dashboard_path.exists():
        return FileResponse(dashboard_path)
    else:
        return HTMLResponse(content="""
        <html>
            <head><title>Dashboard</title></head>
            <body>
                <h1>Dashboard Coming Soon</h1>
                <p>The dashboard HTML file will be available at frontend/dashboard/index.html</p>
            </body>
        </html>
        """)
