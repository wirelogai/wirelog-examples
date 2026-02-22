# Identity Stitching

Demonstrates WireLog's device-to-user identity mapping. Track anonymous events, then call `/identify` to bind the device to a known user. Query the stitched timeline.

## What This Shows

1. Anonymous browsing (only `device_id`, no `user_id`)
2. User signs up → `/identify` binds device to user
3. All previous anonymous events are now attributed to the known user via `distinct_id`
4. Profile enrichment with `user_properties`

## Run

```bash
export WIRELOG_API_KEY="sk_your_secret_key"
python anonymous-to-known.py
python profile-enrichment.py
```
