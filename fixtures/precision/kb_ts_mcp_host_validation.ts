import { hostHeaderValidationResponse, localhostAllowedHostnames } from "@modelcontextprotocol/server";

export async function handle(request: Request, next: (r: Request) => Promise<Response>) {
  const rejected = hostHeaderValidationResponse(request, localhostAllowedHostnames()); // EXPECT_MATCH:sign.pos.kb.dns-rebinding-protection-mcp-ts
  if (rejected) return rejected;
  return next(request);
}
