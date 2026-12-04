// Precision fixture: a server-only admin script with no agent tools must not fire.
import { createClient } from "@supabase/supabase-js";

const admin = createClient(process.env.SUPABASE_URL!, process.env.SUPABASE_SERVICE_ROLE_KEY!); // EXPECT_NONE:sign.agent-tool-service-role-client-ts

export async function backfill() {
  return admin.from("tickets").update({ archived: true }).lt("age", 365);
}
