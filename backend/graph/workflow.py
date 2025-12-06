from backend.graph.state import AgentState
from langgraph.graph import StateGraph, END, START
from backend.graph.nodes.logic_node import logic_node
from backend.graph.nodes.narrator_node import narrator_node
from backend.graph.nodes.archivist_node import archivist_node   

workflow = StateGraph(AgentState)

workflow.add_node("logic_agent", logic_node)
workflow.add_node("narrator", narrator_node)
workflow.add_node("archivist", archivist_node)

workflow.set_entry_point("archivist")
workflow.add_edge("archivist", "logic_agent")
workflow.add_edge( "logic_agent","narrator")
workflow.add_edge("logic_agent", END)

