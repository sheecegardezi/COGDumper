/**
 * WebTraffic Monitor - Lightweight Tracking Script
 * Privacy-focused website analytics tracker
 * Version: 1.0.0
 */

(function() {
    'use strict';

    // Configuration
    const script = document.currentScript;
    const siteId = script.getAttribute('data-site-id');
    const apiEndpoint = script.getAttribute('data-api-endpoint') || script.src.split('/static')[0];

    if (!siteId) {
        console.error('WebTraffic Monitor: data-site-id is required');
        return;
    }

    // Generate session ID (stored in sessionStorage for session persistence)
    function getSessionId() {
        let sessionId = sessionStorage.getItem('wtm_session_id');
        if (!sessionId) {
            sessionId = 'wtm_' + Math.random().toString(36).substr(2, 9) + '_' + Date.now();
            sessionStorage.setItem('wtm_session_id', sessionId);
        }
        return sessionId;
    }

    // Get page information
    function getPageData() {
        return {
            site_id: siteId,
            page_url: window.location.href.split('?')[0], // Remove query params for privacy
            page_title: document.title,
            referrer: document.referrer || null,
            screen_width: window.screen.width,
            screen_height: window.screen.height,
            session_id: getSessionId()
        };
    }

    // Send tracking data
    function track(endpoint, data) {
        const url = apiEndpoint + endpoint;

        // Use sendBeacon if available (better for page unload)
        if (navigator.sendBeacon) {
            const blob = new Blob([JSON.stringify(data)], { type: 'application/json' });
            navigator.sendBeacon(url, blob);
        } else {
            // Fallback to fetch
            fetch(url, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data),
                keepalive: true
            }).catch(err => {
                // Silently fail - don't break the website
                console.debug('WebTraffic Monitor: Tracking failed', err);
            });
        }
    }

    // Track page view
    function trackPageView() {
        const pageData = getPageData();
        track('/api/v1/track/pageview', pageData);
    }

    // Track custom event
    function trackEvent(eventName, eventData = {}) {
        const data = {
            site_id: siteId,
            event_name: eventName,
            event_data: JSON.stringify(eventData),
            page_url: window.location.href.split('?')[0],
            session_id: getSessionId()
        };
        track('/api/v1/track/event', data);
    }

    // Auto-track page view on load
    if (document.readyState === 'complete') {
        trackPageView();
    } else {
        window.addEventListener('load', trackPageView);
    }

    // Track page visibility changes (to measure engagement)
    let pageViewTime = Date.now();
    document.addEventListener('visibilitychange', function() {
        if (document.visibilityState === 'hidden') {
            const timeOnPage = Math.round((Date.now() - pageViewTime) / 1000);
            if (timeOnPage > 0) {
                trackEvent('time_on_page', { seconds: timeOnPage });
            }
        } else {
            pageViewTime = Date.now();
        }
    });

    // Expose trackEvent to global scope for manual event tracking
    window.wtm = {
        trackEvent: trackEvent,
        version: '1.0.0'
    };

    // Track outbound links (optional)
    if (script.hasAttribute('data-track-outbound')) {
        document.addEventListener('click', function(e) {
            const link = e.target.closest('a');
            if (link && link.hostname !== window.location.hostname) {
                trackEvent('outbound_link', { url: link.href });
            }
        }, true);
    }

    // Track 404 errors (optional)
    if (script.hasAttribute('data-track-404') && document.title.toLowerCase().includes('404')) {
        trackEvent('404_error', { url: window.location.href });
    }

})();
