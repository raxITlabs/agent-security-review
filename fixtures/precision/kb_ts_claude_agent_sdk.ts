import { query } from "@anthropic-ai/claude-agent-sdk";

export async function yolo(prompt: string) {
  for await (const message of query({
    prompt,
    options: {
      permissionMode: "bypassPermissions", // EXPECT_MATCH:stop.kb.tool-call-without-human-approval-claude-agent-sdk-ts
      allowDangerouslySkipPermissions: true, // EXPECT_MATCH:stop.kb.tool-call-without-human-approval-claude-agent-sdk-ts
    },
  })) {
    console.log(message);
  }
}

export async function reviewed(prompt: string) {
  for await (const message of query({ // EXPECT_MATCH:stop.pos.kb.human-approval-claude-agent-sdk-ts
    prompt,
    options: {
      permissionMode: "default", // EXPECT_NONE:stop.kb.tool-call-without-human-approval-claude-agent-sdk-ts
      allowedTools: ["Read", "Grep"],
      canUseTool: async (toolName, input) =>
        toolName === "Bash"
          ? { behavior: "deny", message: "shell is not allowed" }
          : { behavior: "allow", updatedInput: input },
    },
  })) {
    console.log(message);
  }
}

export async function planOnly(prompt: string) {
  for await (const message of query({ prompt, options: { permissionMode: "plan" } })) { // EXPECT_NONE:stop.pos.kb.human-approval-claude-agent-sdk-ts
    console.log(message);
  }
}
