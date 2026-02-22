# Agent Analytics

An AI agent that tracks its own actions and queries its own analytics to make decisions. This is the "LLMs by LLMs" pattern — the agent uses WireLog to observe and improve itself.

## What It Does

1. Agent performs tasks (search, summarize, generate)
2. Each action is tracked as an event with properties (duration, token count, success)
3. Agent queries its own performance data to identify patterns
4. Agent adjusts behavior based on analytics (e.g., slow tool → try alternative)

## Run

### Python

```bash
export WIRELOG_API_KEY="sk_your_secret_key"
python agent.py
```

### TypeScript

```bash
export WIRELOG_API_KEY="sk_your_secret_key"
npx tsx agent.ts
```
