import { createTool } from "@mastra/core/tools";
import { StateGraph, MessagesAnnotation, MemorySaver } from "@langchain/langgraph";
import { z } from "zod";

export const wireMoney = createTool({ // EXPECT_MATCH:stop.pos.kb.human-approval-mastra-ts
  id: "wire-money",
  description: "Send a wire transfer",
  inputSchema: z.object({ amount: z.number(), to: z.string() }),
  requireApproval: true,
  execute: async ({ context }) => ({ sent: context.amount }),
});

export const getBalance = createTool({ // EXPECT_NONE:stop.pos.kb.human-approval-mastra-ts
  id: "get-balance",
  description: "Read the balance",
  inputSchema: z.object({ account: z.string() }),
  execute: async ({ context }) => ({ account: context.account, balance: 0 }),
});

declare function callModel(state: typeof MessagesAnnotation.State): Promise<Partial<typeof MessagesAnnotation.State>>;
declare function runTools(state: typeof MessagesAnnotation.State): Promise<Partial<typeof MessagesAnnotation.State>>;

const builder = new StateGraph(MessagesAnnotation)
  .addNode("agent", callModel)
  .addNode("tools", runTools)
  .addEdge("__start__", "agent")
  .addEdge("agent", "tools");

export const reviewedGraph = builder.compile({ checkpointer: new MemorySaver(), interruptBefore: ["tools"] }); // EXPECT_MATCH:stop.pos.kb.human-approval-langgraph-ts
export const autoGraph = builder.compile({ checkpointer: new MemorySaver() }); // EXPECT_NONE:stop.pos.kb.human-approval-langgraph-ts
