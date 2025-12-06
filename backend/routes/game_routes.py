from fastapi import APIRouter, HTTPException
from backend.models.schema import UserRequest, GameResponse
from langgraph.checkpoint.memory import MemorySaver
from backend.graph.workflow import workflow as graph_app


router = APIRouter()
memory = MemorySaver()
app_flow = graph_app.compile(checkpointer=memory)
@router.post("/chat",response_model=GameResponse)
async def chat(request: UserRequest):
    config = {"configurable": {"thread_id": request.session_id}}
    graph_input = {
        "messages": [("user",request.user_input)],
        "user_input": request.user_input,
        "session_id": request.session_id  # <--- ADD THIS LINE
    }

    if request.world_lore:
        graph_input["world_lore"] = request.world_lore.model_dump()

    if request.initial_metrics:
        graph_input["current_metrics"] = request.initial_metrics
        
    try:
        final_state = None
        # stream_mode="values" ensures we get the final updated state of all nodes
        async for event in app_flow.astream(graph_input, config=config, stream_mode="values"):
            final_state = event
            
        if not final_state:
            raise HTTPException(status_code=500, detail="Graph failed to execute")

        last_message = final_state["messages"][-1].content
        
        metrics = final_state.get("current_metrics", {})
        
        return GameResponse(
            message=last_message,
            current_metrics=metrics
        )

    except Exception as e:
        print(f"Error running graph: {e}")
        raise HTTPException(status_code=500, detail=str(e))