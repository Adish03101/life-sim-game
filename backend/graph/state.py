from typing import TypedDict, Annotated, List, Dict, Optional, Any
from langgraph.graph.message import add_messages
from pydantic import BaseModel, Field


class MetricResponse(BaseModel):
    updates: Dict[str, int] = Field(
        description="Key is the metric name, Value is the integer change (delta)."
    )
    reasoning: str = Field(
        description="A short sentence explaining WHY the scores changed."
    )

class AgentState(TypedDict):
    user_input: str
    messages: Annotated[List[Any], add_messages]
    session_id: str

    current_metrics: Dict[str,int]
    world_context: str
    world_lore: Dict[str, Any]
    summary: str