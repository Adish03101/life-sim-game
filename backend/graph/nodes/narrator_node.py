from backend.graph.state import AgentState
from backend.ai_services import llm_narrator
from langchain_core.messages import SystemMessage, RemoveMessage
import json

def summarize_conversation(current_summary, historical_messages):
    # This prompt condenses the history
    prompt = f"""
    Progressively summarize the lines of conversation provided, adding to the previous summary returning a new summary.
    
    CURRENT SUMMARY:
    {current_summary}
    
    NEW LINES:
    {" ".join([m.content for m in historical_messages])}
    
    STRICT INSTRUCTION:
    Keep the summary concise. Focus on key decisions, character meetings, and major plot points.
    """
    response = llm_narrator.invoke([SystemMessage(content=prompt)])
    return response.content

def narrator_node(state: AgentState):
    user_input = state['user_input']
    messages = state.get('messages',[])
    summary = state.get('summary','')
    metrics = state.get('current_metrics',{})
    world_context = state['world_context']
    recent_history = [f"{msg.type}: {msg.content}" for msg in state["messages"][-3:]]


    updates = {}

    if len(messages) > 10:
        keep_message = messages[-2:]
        summary_message = messages[:-2]
        new_summary = summarize_conversation(summary, summary_message)
 

        updates['summary'] = new_summary

        delete_messages = [RemoveMessage(id=m.id) for m in summary_message]
        
        # Update our local variables so the Narrator uses the NEW summary
        summary = new_summary
        
        # Prepare updates to return later
        updates["summary"] = new_summary
        updates["messages"] = delete_messages

    SYSTEM_PROMPT = f"""
    You are the Narrator of a Simulation Game.

    ### 0. CURRENT USER MESSAGE:
    {user_input}
    
    ### 1. THE STORY SO FAR:
    {summary}
    
    ### 2. CURRENT SCENE:
    {json.dumps(recent_history, indent=2)}

    ### 2. RELEVANT LORE & RULES:
    {world_context}
    
    ### 3. CURRENT CHARACTER STATS:
    {metrics}
    (Reflect these stats in the narrative. Low money = poor environment. High stress = erratic behavior.)
    
    ### INSTRUCTIONS:
    - Continue the story based on the USER INPUT below.
    - Be immersive.
    - Do not repeat the summary, just move the plot forward.
    """
    
    # We pass the user's latest input implicitly via the 'messages' list in the LLM call
    # But explicitly sending the system prompt first.
    response = llm_narrator.invoke([SystemMessage(content=SYSTEM_PROMPT)] + messages)
    
    if "messages" not in updates:
        updates["messages"] = []
    
    updates["messages"].append(response)
    
    return updates
