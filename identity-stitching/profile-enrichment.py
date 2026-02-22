"""
Profile enrichment: set user properties and query by profile fields.

Shows $set, $set_once, $add operations and querying by user.email_domain.

Requires: pip install wirelog
Set WIRELOG_API_KEY to your sk_ key.
"""

from __future__ import annotations

from wirelog import WireLog

wl = WireLog()

print("=== Profile Enrichment Demo ===\n")

# Create a few users with profile data
users = [
    {
        "user_id": "alice@acme.org",
        "props": {"email": "alice@acme.org", "plan": "pro", "company": "Acme Corp"},
    },
    {
        "user_id": "bob@acme.org",
        "props": {"email": "bob@acme.org", "plan": "pro", "company": "Acme Corp"},
    },
    {
        "user_id": "carol@bigco.com",
        "props": {"email": "carol@bigco.com", "plan": "free", "company": "BigCo"},
    },
]

print("Step 1: Setting user profiles...")
for u in users:
    wl.identify(
        u["user_id"],
        user_properties=u["props"],
        user_property_ops={
            "$set_once": {"signup_source": "organic"},
            "$add": {"login_count": 1},
        },
    )
    print(f"  Identified {u['user_id']}")

# Track some events
print("\nStep 2: Tracking events...")
for u in users:
    wl.track("page_view", user_id=u["user_id"], event_properties={"page": "/dashboard"})
    wl.track("feature_used", user_id=u["user_id"], event_properties={"feature": "query"})
print("  Tracked page_view + feature_used for all users")

# Query by profile field (email_domain)
print("\nStep 3: Query events for acme.org users...")
result = wl.query('* | where user.email_domain = "acme.org" | last 1d | count by event_type')
print(result)

# List users directory
print("\nStep 4: Users directory...")
result = wl.query("users | list")
print(result)

# Query by plan
print("\nStep 5: Pro plan activity by user...")
result = wl.query('* | where user.plan = "pro" | last 1d | count by user_id')
print(result)
