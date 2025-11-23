# Tracking Script Usage

## Basic Implementation

Add this script to your website's HTML, just before the closing `</body>` tag:

```html
<script
    src="https://your-analytics-domain.com/static/js/tracker.js"
    data-site-id="your-unique-site-id"
    defer
></script>
```

## Configuration Options

### Required Attributes

- `data-site-id`: Your unique site identifier (required)

### Optional Attributes

- `data-api-endpoint`: Custom API endpoint (default: auto-detected from script source)
- `data-track-outbound`: Track clicks on external links
- `data-track-404`: Track 404 error pages

## Example with All Options

```html
<script
    src="https://your-analytics-domain.com/static/js/tracker.js"
    data-site-id="my-website"
    data-track-outbound
    data-track-404
    defer
></script>
```

## Manual Event Tracking

Track custom events in your JavaScript:

```javascript
// Track a button click
document.getElementById('signup-button').addEventListener('click', function() {
    wtm.trackEvent('signup_click', {
        button: 'header_cta',
        plan: 'premium'
    });
});

// Track form submission
wtm.trackEvent('form_submit', {
    form_name: 'contact_form'
});

// Track video play
wtm.trackEvent('video_play', {
    video_id: 'intro_video',
    duration: 120
});
```

## Privacy Features

- ✅ No cookies used
- ✅ IP addresses are hashed (not stored)
- ✅ Query parameters stripped from URLs
- ✅ Respects Do Not Track (optional)
- ✅ GDPR compliant by default
- ✅ Lightweight (~2KB)

## Browser Support

- Chrome/Edge: ✅
- Firefox: ✅
- Safari: ✅
- Opera: ✅
- IE11: ✅ (with fetch polyfill)
