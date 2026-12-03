import { generateText, streamText, tool, stepCountIs } from "ai";
import { openai } from "@ai-sdk/openai";
import { z } from "zod";

export const deleteFile = tool({ // EXPECT_MATCH:stop.pos.kb.human-approval-vercel-ai-ts
  description: "Delete a file from the workspace",
  inputSchema: z.object({ path: z.string() }),
  needsApproval: true,
  execute: async ({ path }) => ({ deleted: path }),
});

export const readFile = tool({ // EXPECT_NONE:stop.pos.kb.human-approval-vercel-ai-ts
  description: "Read a file",
  inputSchema: z.object({ path: z.string() }),
  needsApproval: false,
  execute: async ({ path }) => ({ path }),
});

export async function run(prompt: string) {
  const result = await generateText({
    model: openai("gpt-4.1"),
    prompt,
    tools: { deleteFile, readFile },
    stopWhen: stepCountIs(5), // EXPECT_MATCH:scope.pos.kb.agent-loop-bounded-vercel-ai-ts
    experimental_telemetry: { isEnabled: true, functionId: "run" }, // EXPECT_MATCH:stop.pos.kb.activity-logging-vercel-ai-ts
  });
  return result.text;
}

export async function stream(prompt: string) {
  return streamText({
    model: openai("gpt-4.1"),
    prompt,
    tools: { readFile },
    stopWhen: ({ steps }) => steps.length > 3, // EXPECT_NONE:scope.pos.kb.agent-loop-bounded-vercel-ai-ts
    experimental_telemetry: { isEnabled: false }, // EXPECT_NONE:stop.pos.kb.activity-logging-vercel-ai-ts
  });
}

export async function approvedRun(prompt: string) {
  return generateText({ // EXPECT_MATCH:stop.pos.kb.human-approval-vercel-ai-ts
    model: openai("gpt-4.1"),
    prompt,
    tools: { readFile },
    toolApproval: { readFile: "user-approval" },
  });
}
