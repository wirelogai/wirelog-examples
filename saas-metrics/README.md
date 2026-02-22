# SaaS Metrics

Annotated query examples for key SaaS analytics: funnels, retention, conversion rates, and B2B/B2C segmentation.

No code to run — this is a reference of query patterns. Replace `<placeholders>` with your real event names.

## How to Use

1. Discover your event names first:
   ```
   * | last 30d | count by event_type | top 20
   ```
2. Pick queries below that match your use case
3. Replace placeholders with your events
4. Run via `POST /query` with your `sk_` key
