# 📊 WebTraffic Monitor

A privacy-focused, self-hosted website analytics platform built with FastAPI and vanilla JavaScript. Track your website traffic without compromising user privacy.

## ✨ Features

- 🔒 **Privacy-First**: No cookies, IP hashing, GDPR compliant by default
- 🚀 **Lightweight**: Tracking script is under 2KB
- 📊 **Real-time Analytics**: Monitor active visitors and page views in real-time
- 🎯 **Custom Events**: Track custom user interactions and events
- 📱 **Device & Browser Analytics**: Understand your audience's technology
- 🌍 **Geographic Data**: Optional geolocation tracking
- 🐳 **Docker Ready**: Easy deployment with Docker and Docker Compose
- 📈 **Beautiful Dashboard**: Clean, responsive analytics dashboard
- 🔌 **API-First**: RESTful API for integrations and custom dashboards

## 🚀 Quick Start

### Option 1: Docker (Recommended)

```bash
# Clone the repository
git clone https://github.com/yourusername/webtraffic-monitor.git
cd webtraffic-monitor

# Start with Docker Compose
docker-compose up -d

# Access the dashboard at http://localhost:8000
```

### Option 2: Local Development

```bash
# Clone the repository
git clone https://github.com/yourusername/webtraffic-monitor.git
cd webtraffic-monitor

# Install dependencies
pip install -r requirements.txt

# Run the application
cd backend
python -m uvicorn app.main:app --reload

# Access the dashboard at http://localhost:8000
```

## 📦 Installation on Your Website

Add this single line to your website's HTML, just before the closing `</body>` tag:

```html
<script
    src="https://your-analytics-domain.com/static/js/tracker.js"
    data-site-id="your-unique-site-id"
    defer
></script>
```

### Configuration Options

```html
<script
    src="https://your-analytics-domain.com/static/js/tracker.js"
    data-site-id="my-website"
    data-track-outbound
    data-track-404
    defer
></script>
```

- `data-site-id`: Your unique site identifier (required)
- `data-track-outbound`: Track clicks on external links
- `data-track-404`: Track 404 error pages

## 📊 Using the Dashboard

1. Navigate to `http://your-domain.com/dashboard`
2. Enter your site ID
3. Select the time period you want to analyze
4. View your analytics!

### Dashboard Features

- **Overview Stats**: Total views, unique visitors, sessions, average duration
- **Time Series Chart**: Page views over time
- **Top Pages**: Most visited pages on your site
- **Referrers**: Where your traffic is coming from
- **Device & Browser Analytics**: Technology breakdown
- **Real-time Monitoring**: See active visitors and recent page views

## 🔌 API Endpoints

### Track Page View

```bash
POST /api/v1/track/pageview
Content-Type: application/json

{
  "site_id": "your-site-id",
  "page_url": "https://example.com/page",
  "page_title": "Page Title",
  "referrer": "https://google.com",
  "screen_width": 1920,
  "screen_height": 1080,
  "session_id": "abc123"
}
```

### Track Custom Event

```bash
POST /api/v1/track/event
Content-Type: application/json

{
  "site_id": "your-site-id",
  "event_name": "button_click",
  "event_data": "{\"button\":\"signup\"}",
  "page_url": "https://example.com/page",
  "session_id": "abc123"
}
```

### Get Analytics Stats

```bash
GET /api/v1/stats/{site_id}?days=7
```

### Get Real-time Stats

```bash
GET /api/v1/realtime/{site_id}
```

## 📝 Custom Event Tracking

Track custom events in your JavaScript:

```javascript
// Track a button click
document.getElementById('signup-btn').addEventListener('click', function() {
    wtm.trackEvent('signup_click', {
        plan: 'premium',
        source: 'homepage'
    });
});

// Track form submission
wtm.trackEvent('form_submit', {
    form_name: 'contact_form'
});

// Track video play
wtm.trackEvent('video_play', {
    video_id: 'intro',
    duration: 120
});
```

## 🏗️ Project Structure

```
webtraffic-monitor/
├── backend/
│   └── app/
│       ├── main.py              # FastAPI application
│       ├── models/
│       │   ├── database.py      # Database setup
│       │   └── schemas.py       # Pydantic models
│       ├── routes/
│       │   ├── analytics.py     # Analytics endpoints
│       │   └── dashboard.py     # Dashboard routes
│       └── utils/
│           └── geo.py           # Geolocation utilities
├── frontend/
│   ├── dashboard/
│   │   └── index.html           # Analytics dashboard
│   └── tracker/
│       └── README.md            # Tracker documentation
├── static/
│   └── js/
│       └── tracker.js           # Tracking script
├── data/                        # SQLite database (auto-created)
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

## 🔧 Configuration

Copy `.env.example` to `.env` and configure:

```env
HOST=0.0.0.0
PORT=8000
ALLOWED_ORIGINS=*
DATABASE_URL=sqlite:///./data/analytics.db
```

## 🛡️ Privacy & Security

### Privacy Features

- ✅ **No Cookies**: Uses sessionStorage for session tracking
- ✅ **IP Hashing**: IP addresses are hashed, never stored in plain text
- ✅ **No Personal Data**: No tracking of personal information
- ✅ **Query Parameter Stripping**: URLs are cleaned before storage
- ✅ **Anonymous by Default**: No user identification
- ✅ **GDPR Compliant**: Built with privacy regulations in mind

### Security Best Practices

1. **Use HTTPS**: Always deploy with SSL/TLS certificates
2. **Configure CORS**: Set specific allowed origins in production
3. **Rate Limiting**: Implement rate limiting for production (recommended)
4. **Database Backups**: Regularly backup your analytics database
5. **Update Dependencies**: Keep all dependencies up to date

## 📈 Upgrading to Production

### Use PostgreSQL Instead of SQLite

```python
# In backend/app/models/database.py
DATABASE_URL = "postgresql://user:password@localhost/dbname"
```

### Add GeoIP Support

```bash
# Install GeoIP library
pip install geoip2

# Configure in .env
GEOIP_PROVIDER=maxmind
GEOIP_API_KEY=your_api_key
```

### Deploy with Nginx

```nginx
server {
    listen 80;
    server_name analytics.yourdomain.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

## 🧪 Testing

```bash
# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run tests
pytest tests/
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [FastAPI](https://fastapi.tiangolo.com/)
- Inspired by privacy-focused analytics tools like Plausible and Simple Analytics

## 📞 Support

- 📧 Email: support@yourproject.com
- 🐛 Issues: [GitHub Issues](https://github.com/yourusername/webtraffic-monitor/issues)
- 📖 Documentation: [Full Documentation](https://github.com/yourusername/webtraffic-monitor/wiki)

## 🗺️ Roadmap

- [ ] Export analytics data (CSV, JSON)
- [ ] Email reports
- [ ] Custom goals and conversions
- [ ] A/B testing support
- [ ] Advanced filtering and segmentation
- [ ] Mobile app for monitoring
- [ ] Multi-user support with authentication
- [ ] Custom dashboards
- [ ] Funnel analysis
- [ ] Heatmap integration

---

Made with ❤️ for privacy-conscious website owners
