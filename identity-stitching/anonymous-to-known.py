"""
Identity stitching: anonymous → known user.

Shows how pre-identify events are attributed to a user after /identify is called.

Requires: pip install wirelog
Set WIRELOG_API_KEY to your sk_ key.
"""

from __future__ import annotations

from wirelog import WireLog

wl = WireLog()

DEVICE_ID = "dev_anon_demo_001"
USER_ID = "alice@acme.org"

print("=== Identity Stitching Demo ===\n")

# Step 1: Anonymous browsing (only device_id, no user_id)
print("Step 1: Anonymous browsing...")
wl.track("page_view", device_id=DEVICE_ID, event_properties={"page": "/home"})
wl.track("page_view", device_id=DEVICE_ID, event_properties={"page": "/pricing"})
wl.track("page_view", device_id=DEVICE_ID, event_properties={"page": "/docs"})
print(f"  Tracked 3 anonymous page_views with device_id={DEVICE_ID}")

# Step 2: User signs up → identify
print("\nStep 2: User signs up, calling /identify...")
wl.identify(
    USER_ID,
    device_id=DEVICE_ID,
    user_properties={"email": USER_ID, "plan": "free"},
)
print(f"  Bound device_id={DEVICE_ID} → user_id={USER_ID}")

# Step 3: Post-login events (now have both user_id and device_id)
print("\nStep 3: Post-login events...")
wl.track(
    "feature_used",
    user_id=USER_ID,
    device_id=DEVICE_ID,
    event_properties={"feature": "query_builder"},
)
print("  Tracked feature_used event")

# Step 4: Query the stitched timeline
print("\nStep 4: Querying stitched user timeline...")
timeline = wl.query(f'user "{USER_ID}" | last 1d | list')
print(timeline)

# Step 5: Unique users count (distinct_id stitches anonymous + known)
print("\nStep 5: Unique users (distinct_id)...")
uniques = wl.query("* | last 1d | unique distinct_id")
print(uniques)
