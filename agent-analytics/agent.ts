/**
 * Agent that tracks its own actions and queries its own analytics.
 *
 * Demonstrates the "LLMs by LLMs" pattern: an AI agent using WireLog
 * to observe its own behavior and make data-driven decisions.
 *
 * Requires: npm install wirelog
 * Set WIRELOG_API_KEY to your sk_ key.
 */

import { WireLog } from "wirelog";

const wl = new WireLog(); // reads WIRELOG_API_KEY and WIRELOG_HOST from env
const AGENT_ID = "agent_demo_001";

function sleep(ms: number): Promise<void> {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function simulateToolCall(
  toolName: string,
): Promise<{
  tool: string;
  duration_ms: number;
  success: boolean;
  tokens_used: number;
}> {
  const start = Date.now();
  const latencyMs = Math.floor(Math.random() * 1950) + 50;
  await sleep(latencyMs);
  const success = Math.random() > 0.1;
  const duration = Date.now() - start;

  return {
    tool: toolName,
    duration_ms: duration,
    success,
    tokens_used: Math.floor(Math.random() * 4900) + 100,
  };
}

async function main(): Promise<void> {
  console.log("=== Agent Analytics Demo ===\n");

  // Phase 1: Execute some tool calls
  const tools = ["web_search", "code_gen", "summarize", "file_read", "web_search"];
  console.log("Phase 1: Running tool calls...");
  for (const tool of tools) {
    const result = await simulateToolCall(tool);
    await wl.track({
      event_type: "agent_tool_call",
      user_id: AGENT_ID,
      event_properties: {
        tool: result.tool,
        duration_ms: result.duration_ms,
        success: result.success,
        tokens_used: result.tokens_used,
      },
    });
    const status = result.success ? "ok" : "FAILED";
    console.log(`  ${tool}: ${result.duration_ms}ms [${status}]`);
  }

  // Phase 2: Analyze own performance
  console.log("\nPhase 2: Querying own analytics...");
  const perf = await wl.query(
    "agent_tool_call | last 1d | avg event_properties.duration_ms by event_properties.tool",
  );
  console.log(perf);

  // Phase 3: Make a decision based on data
  console.log("\nPhase 3: Making data-driven decision...");
  const slowest = await wl.query(
    "agent_tool_call | last 1d | avg event_properties.duration_ms by event_properties.tool | sort avg desc | top 3",
  );
  console.log("Slowest tools:");
  console.log(slowest);

  await wl.track({
    event_type: "agent_decision",
    user_id: AGENT_ID,
    event_properties: {
      decision: "cache_heavy_queries",
      reason: "web_search avg latency high — will cache results for repeated queries",
    },
  });
  console.log("\nDecision tracked: cache_heavy_queries");

  // Phase 4: Summary
  console.log("\n--- Event Summary ---");
  const summary = await wl.query("* | last 1d | count by event_type");
  console.log(summary);
}

main().catch(console.error);
