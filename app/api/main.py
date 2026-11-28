from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
import uvicorn
from langgraph.graph import StateGraph, END
from langchain_aws import ChatBedrock
from typing import TypedDict, Annotated
import operator

app = FastAPI(title="AI Platform API")

class AgentState(TypedDict):
    messages: Annotated[list, operator.add]
    thread_id: str

# LangGraph assistant loop
def build_graph():
    llm = ChatBedrock(
        model_id="anthropic.claude-3-5-haiku-20241022-v1:0",  # Claude Haiku equivalent
        region_name="us-east-1"
    )

    def route_question(state):
        # Route logic
        return {"messages": state["messages"] + [{"role": "assistant", "content": "Routing..."}]}

    def call_model(state):
        response = llm.invoke(state["messages"])
        return {"messages": state["messages"] + [response]}

    graph = StateGraph(AgentState)
    graph.add_node("route", route_question)
    graph.add_node("model", call_model)
    graph.set_entry_point("route")
    graph.add_edge("route", "model")
    graph.add_edge("model", END)
    return graph.compile()

graph = build_graph()

@app.post("/api/chat")
async def chat(request: Request):
    body = await request.json()
    # Stream SSE response
    async def event_stream():
        result = graph.invoke({"messages": body.get("messages", []), "thread_id": "demo"})
        yield f"data: {result}\n\n"
    return StreamingResponse(event_stream(), media_type="text/event-stream")

@app.get("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
