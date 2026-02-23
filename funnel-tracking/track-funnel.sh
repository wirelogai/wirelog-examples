#!/usr/bin/env bash
set -euo pipefail

HOST="${WIRELOG_HOST:-https://api.wirelog.ai}"
PK="${WIRELOG_PK:?Set WIRELOG_PK to your public key}"
SK="${WIRELOG_SK:?Set WIRELOG_SK to your secret key}"

echo "=== Funnel Tracking Demo ==="
echo ""

# Simulate 10 users going through a funnel with drop-off
for i in $(seq 1 10); do
  USER="funnel_user_$i"

  # Everyone signs up
  curl -s -X POST "$HOST/track" \
    -H "X-API-Key: $PK" -H "Content-Type: application/json" \
    -d "{\"event_type\":\"signup\",\"user_id\":\"$USER\",\"event_properties\":{\"plan\":\"free\"}}" > /dev/null

  # 7 of 10 activate
  if [ "$i" -le 7 ]; then
    curl -s -X POST "$HOST/track" \
      -H "X-API-Key: $PK" -H "Content-Type: application/json" \
      -d "{\"event_type\":\"activate\",\"user_id\":\"$USER\"}" > /dev/null
  fi

  # 3 of 10 purchase
  if [ "$i" -le 3 ]; then
    curl -s -X POST "$HOST/track" \
      -H "X-API-Key: $PK" -H "Content-Type: application/json" \
      -d "{\"event_type\":\"purchase\",\"user_id\":\"$USER\",\"event_properties\":{\"amount\":29.99}}" > /dev/null
  fi
done

echo "Tracked 10 users through signup → activate → purchase funnel."
echo ""

echo "--- Funnel Analysis ---"
curl -s -X POST "$HOST/query" \
  -H "X-API-Key: $SK" -H "Content-Type: application/json" \
  -d '{"q":"funnel signup -> activate -> purchase | last 7d"}'
echo ""
echo ""

echo "--- Event Counts ---"
curl -s -X POST "$HOST/query" \
  -H "X-API-Key: $SK" -H "Content-Type: application/json" \
  -d '{"q":"* | last 7d | count by event_type"}'
echo ""
echo ""

echo "--- Conversion Formula ---"
curl -s -X POST "$HOST/query" \
  -H "X-API-Key: $SK" -H "Content-Type: application/json" \
  -d '{"q":"formula count(purchase) / count(signup) | last 7d"}'
echo ""
