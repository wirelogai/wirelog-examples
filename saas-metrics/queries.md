# SaaS Query Recipes

Replace `<placeholders>` with your real event names. Discover them first:

```
* | last 30d | count by event_type | top 20
```

## Growth & Activation

Weekly signups:
```
<signup_event> | last 12w | count by week
```

Signup-to-activation funnel:
```
funnel <signup_event> -> <activation_event> -> <core_usage_event> | last 30d
```

Funnel by platform:
```
funnel <signup_event> -> <activation_event> -> <purchase_event> | last 30d | by _platform
```

Conversion rate:
```
formula count(<purchase_event>) / count(<signup_event>) | last 30d
```

## Retention

Signup retention (how many users who signed up came back):
```
retention <signup_event> | last 90d
```

Feature retention (signed up → returned to use feature):
```
retention <signup_event> returning <core_usage_event> | last 90d
```

## Engagement

Daily active users:
```
* | last 30d | unique distinct_id by day
```

Weekly active users:
```
* | last 12w | unique distinct_id by week
```

Sessions:
```
sessions | last 7d
```

User paths:
```
paths from <start_event> | last 30d | depth 8
```

## B2B Segmentation

Activity by company domain:
```
* | last 12w | count by user.email_domain | sort count desc | top 20
```

Single company deep-dive:
```
* | where user.email_domain = "acme.org" | last 30d | count by event_type
```

Per-user activity for a company:
```
<core_usage_event> | where user.email_domain = "acme.org" | last 12w | count by week, user.email
```

Weekly active users by company:
```
* | where user.email_domain = "acme.org" | last 12w | unique distinct_id by week
```

Enterprise plan engagement:
```
* | where user.plan = "enterprise" | last 12w | unique distinct_id by week
```

## B2C Segmentation

Signups by acquisition channel:
```
<signup_event> | where user.acquisition_channel = "paid" | last 12w | unique distinct_id by week
```

Revenue by week:
```
<purchase_event> | last 12w | sum event_properties.amount by week
```

Churn trend:
```
<churn_event> | last 12w | count by week
```

## User Directory

List users from a domain:
```
users | where email_domain = "acme.org" | list
```

Single user timeline:
```
user "alice@acme.org" | last 90d | list
```

All recent users:
```
users | list
```
