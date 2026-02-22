# JS SDK Web

Minimal browser integration with the WireLog JS SDK. Open `index.html` in a browser to see auto page view tracking and manual event tracking.

## Setup

1. Replace `pk_YOUR_PUBLIC_KEY` in `index.html` with your actual public key
2. Replace `YOUR_HOST` with your WireLog host (e.g., `wirelog.ai`)
3. Open `index.html` in a browser
4. Click buttons to trigger events
5. Query results with your secret key:
   ```
   * | last 1d | count by event_type
   ```
