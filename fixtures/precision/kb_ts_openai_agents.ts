import { Agent, run, tool, setTracingDisabled } from "@openai/agents";
import type { InputGuardrail, OutputGuardrail } from "@openai/agents";
import { z } from "zod";

setTracingDisabled(true); // EXPECT_MATCH:stop.kb.tracing-disabled-openai-agents-ts

export function keepTracing() {
  setTracingDisabled(false); // EXPECT_NONE:stop.kb.tracing-disabled-openai-agents-ts
}

const refund = tool({ // EXPECT_MATCH:stop.pos.kb.human-approval-openai-agents-ts
  name: "refund",
  description: "Refund an order",
  parameters: z.object({ orderId: z.string() }),
  needsApproval: true,
  execute: async ({ orderId }) => `refunded ${orderId}`,
});

const lookup = tool({ // EXPECT_NONE:stop.pos.kb.human-approval-openai-agents-ts
  name: "lookup",
  description: "Look up an order",
  parameters: z.object({ orderId: z.string() }),
  execute: async ({ orderId }) => `order ${orderId}`,
});

declare const injectionCheck: InputGuardrail;
declare const piiCheck: OutputGuardrail;

export const support = new Agent({ // EXPECT_MATCH:stop.pos.kb.input-guardrail-openai-agents-ts
  name: "support",
  instructions: "Help customers with orders.",
  tools: [refund, lookup],
  inputGuardrails: [injectionCheck],
});

export const writer = new Agent({ // EXPECT_MATCH:stop.pos.kb.output-guardrail-openai-agents-ts
  name: "writer",
  instructions: "Draft replies.",
  outputGuardrails: [piiCheck],
});

export const plain = new Agent({ // EXPECT_NONE:stop.pos.kb.input-guardrail-openai-agents-ts
  name: "plain",
  instructions: "Answer questions.",
  inputGuardrails: [],
});

export async function main() {
  return run(support, "refund order 42");
}
