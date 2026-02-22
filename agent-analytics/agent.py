"""
Agent that tracks its own actions and queries its own analytics.

Demonstrates the "LLMs by LLMs" pattern: an AI agent using WireLog
to observe its own behavior and make data-driven decisions.

Requires: pip install wirelog
Set WIRELOG_API_KEY to your sk_ key.
"""

from __future__ import annotations

import random
import time

from wirelog import WireLog

wl = WireLog()  # reads WIRELOG_API_KEY and WIRELOG_HOST from env

AGENT_ID = "agent_demo_001"


def simulate_tool_call(tool_name: str) -> dict:
    """Simulate an agent tool call with random latency and success."""
    start = time.time()
    latency_ms = random.randint(50, 2000)
    time.sleep(latency_ms / 1000)
    success = random.random() > 0.1  # 90% success rate
    duration = round((time.time() - start) * 1000)

    return {
        "tool": tool_name,
        "duration_ms": duration,
        "success": success,
        "tokens_used": random.randint(100, 5000),
    }


def track_tool_call(result: dict) -> None:
    """Track a tool call event."""
    wl.track(
        "agent_tool_call",
        user_id=AGENT_ID,
        event_properties={
            "tool": result["tool"],
            "duration_ms": result["duration_ms"],
            "success": result["success"],
            "tokens_used": result["tokens_used"],
        },
    )


def track_decision(decision: str, reason: str) -> None:
    """Track an agent decision."""
    wl.track(
        "agent_decision",
        user_id=AGENT_ID,
        event_properties={"decision": decision, "reason": reason},
    )


def analyze_performance() -> str:
    """Query own performance data and return the Markdown result."""
    return wl.query(
        "agent_tool_call | last 1d | avg event_properties.duration_ms by event_properties.tool"
    )


def main() -> None:
    print("=== Agent Analytics Demo ===\n")

    # Phase 1: Execute some tool calls
    tools = ["web_search", "code_gen", "summarize", "file_read", "web_search"]
    print("Phase 1: Running tool calls...")
    for tool in tools:
        result = simulate_tool_call(tool)
        track_tool_call(result)
        status = "ok" if result["success"] else "FAILED"
        print(f"  {tool}: {result['duration_ms']}ms [{status}]")

    # Phase 2: Analyze own performance
    print("\nPhase 2: Querying own analytics...")
    perf = analyze_performance()
    print(perf)

    # Phase 3: Make a decision based on data
    print("\nPhase 3: Making data-driven decision...")
    # Query which tools are slowest
    slowest = wl.query(
        "agent_tool_call | last 1d | avg event_properties.duration_ms by event_properties.tool | sort avg desc | top 3"
    )
    print("Slowest tools:")
    print(slowest)

    track_decision(
        decision="cache_heavy_queries",
        reason="web_search avg latency high — will cache results for repeated queries",
    )
    print("\nDecision tracked: cache_heavy_queries")

    # Phase 4: Summary
    print("\n--- Event Summary ---")
    summary = wl.query("* | last 1d | count by event_type")
    print(summary)


if __name__ == "__main__":
    main()
