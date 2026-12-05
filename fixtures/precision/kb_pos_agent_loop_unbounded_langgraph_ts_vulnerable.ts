import { StateGraph } from "@langchain/langgraph";

async function run() {
  const graph = new StateGraph({ channels: {} });
  const app = graph.compile();
  return app.invoke({}, { recursionLimit: 10 });
}
