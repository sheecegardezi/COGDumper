"""
Main FastAPI application for WebTraffic Monitor
"""
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import uvicorn

from app.routes import analytics, dashboard
from app.models.database import init_db

app = FastAPI(
    title="WebTraffic Monitor",
    description="Privacy-focused website analytics platform",
    version="1.0.0"
)

# CORS middleware - configure based on your needs
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database on startup
@app.on_event("startup")
async def startup_event():
    init_db()

# Include routers
app.include_router(analytics.router, prefix="/api/v1", tags=["analytics"])
app.include_router(dashboard.router, prefix="/dashboard", tags=["dashboard"])

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <html>
        <head>
            <title>WebTraffic Monitor</title>
            <style>
                body {
                    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
                    max-width: 800px;
                    margin: 50px auto;
                    padding: 20px;
                    line-height: 1.6;
                }
                h1 { color: #2c3e50; }
                .button {
                    display: inline-block;
                    padding: 10px 20px;
                    margin: 10px 10px 10px 0;
                    background: #3498db;
                    color: white;
                    text-decoration: none;
                    border-radius: 5px;
                }
                .button:hover { background: #2980b9; }
                code {
                    background: #f4f4f4;
                    padding: 2px 6px;
                    border-radius: 3px;
                }
                pre {
                    background: #f4f4f4;
                    padding: 15px;
                    border-radius: 5px;
                    overflow-x: auto;
                }
            </style>
        </head>
        <body>
            <h1>🚀 WebTraffic Monitor</h1>
            <p>Privacy-focused, self-hosted website analytics platform</p>

            <a href="/dashboard" class="button">View Dashboard</a>
            <a href="/docs" class="button">API Documentation</a>

            <h2>Quick Start</h2>
            <p>Add this tracking script to your website:</p>
            <pre><code>&lt;script src="http://your-domain.com/static/js/tracker.js"
        data-site-id="your-site-id"
        defer&gt;&lt;/script&gt;</code></pre>

            <h2>Features</h2>
            <ul>
                <li>✅ Privacy-focused (no cookies, anonymous tracking)</li>
                <li>✅ GDPR compliant</li>
                <li>✅ Real-time analytics</li>
                <li>✅ Lightweight tracker (&lt;2KB)</li>
                <li>✅ Self-hosted</li>
                <li>✅ No external dependencies</li>
            </ul>
        </body>
    </html>
    """

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
