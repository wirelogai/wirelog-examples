#!/usr/bin/env bash
set -euo pipefail

# WireLog curl quickstart
# Set WIRELOG_PK, WIRELOG_SK, and optionally WIRELOG_HOST before running.

HOST="${WIRELOG_HOST:-https://api.wirelog.ai}"
PK="${WIRELOG_PK:?Set WIRELOG_PK to your public key (pk_...)}"
SK="${WIRELOG_SK:?Set WIRELOG_SK to your secret key (sk_...)}"

echo "=== WireLog curl quickstart ==="
echo "Host: $HOST"
echo ""

# 1. Track some events
echo "--- Tracking events ---"

curl -s -X POST "$HOST/track" \
  -H "X-API-Key: $PK" \
  -H "Content-Type: application/json" \
  -d '{
    "event_type": "page_view",
    "user_id": "demo_user_1",
    "device_id": "dev_quickstart",
    "event_properties": {"page": "/home", "referrer": "google"}
  }'
echo ""

curl -s -X POST "$HOST/track" \
  -H "X-API-Key: $PK" \
  -H "Content-Type: application/json" \
  -d '{
    "event_type": "signup",
    "user_id": "demo_user_1",
    "device_id": "dev_quickstart",
    "event_properties": {"plan": "free", "source": "organic"}
  }'
echo ""

curl -s -X POST "$HOST/track" \
  -H "X-API-Key: $PK" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [
      {"event_type": "page_view", "user_id": "demo_user_2", "event_properties": {"page": "/pricing"}},
      {"event_type": "page_view", "user_id": "demo_user_2", "event_properties": {"page": "/docs"}},
      {"event_type": "signup", "user_id": "demo_user_2", "event_properties": {"plan": "pro"}}
    ]
  }'
echo ""

echo "Events tracked."
echo ""

# 2. Identify a user
echo "--- Identifying user ---"

curl -s -X POST "$HOST/identify" \
  -H "X-API-Key: $PK" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "demo_user_1",
    "device_id": "dev_quickstart",
    "user_properties": {"email": "demo@example.com", "plan": "free"}
  }'
echo ""

echo "User identified."
echo ""

# 3. Query events
echo "--- Querying: event types (last 30d) ---"

curl -s -X POST "$HOST/query" \
  -H "X-API-Key: $SK" \
  -H "Content-Type: application/json" \
  -d '{"q": "* | last 30d | count by event_type | top 20"}'
echo ""
echo ""

echo "--- Querying: signups by day ---"

curl -s -X POST "$HOST/query" \
  -H "X-API-Key: $SK" \
  -H "Content-Type: application/json" \
  -d '{"q": "signup | last 7d | count by day"}'
echo ""
echo ""

echo "=== Done! ==="
