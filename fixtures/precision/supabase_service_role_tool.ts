// Precision fixture for sign.agent-tool-service-role-client-ts.
import { tool } from "ai";
import { createClient } from "@supabase/supabase-js";
import { z } from "zod";

const admin = createClient(process.env.SUPABASE_URL!, process.env.SUPABASE_SERVICE_ROLE_KEY!); // EXPECT_MATCH:sign.agent-tool-service-role-client-ts
const admin2 = createClient(url, serviceRoleKey, { auth: { persistSession: false } }); // EXPECT_MATCH:sign.agent-tool-service-role-client-ts
const scoped = createClient(process.env.SUPABASE_URL!, process.env.SUPABASE_ANON_KEY!); // EXPECT_NONE:sign.agent-tool-service-role-client-ts

export const readTicket = tool({
  description: "Read a support ticket",
  parameters: z.object({ id: z.string() }),
  execute: async ({ id }) => scoped.from("tickets").select().eq("id", id),
});
