# curl quickstart

Zero-dependency getting started with WireLog. Just curl.

## Setup

```bash
export WIRELOG_PK="pk_your_public_key"
export WIRELOG_SK="sk_your_secret_key"
export WIRELOG_HOST="https://api.wirelog.ai"
```

## Run

```bash
./quickstart.sh
```

This will:
1. Track a few test events
2. Identify a user
3. Query the events back
4. Show the Markdown table output
