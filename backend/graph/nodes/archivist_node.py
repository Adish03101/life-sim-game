from backend.graph.state import AgentState
from backend.ai_services import llm
from langchain_core.messages import SystemMessage
import json



def archivist_node(state: AgentState):
    """
    ### Role: The Librarian / Context Manager
    
    **Input:** - `messages`: To see the latest user request.
    - `world_context`: Current active lore.
    
    **Process:**
    - Checks the simulated Vector DB / Lore Dictionary.
    - Extracts ONLY facts relevant to the current user input.
    - Updates the 'world_context' string.
    
    **Output:**
    - Updates `world_context`.
    """
    user_msg = state['user_input']
    messages = state.get('messages',[])#gets a dict
    lore_data = state.get("world_lore", {"info": "No lore provided"})
    history_context = ""
    if messages:
        recent = state['messages'][-3:]
        history_context = "\n".join([m.content for m in recent])
    SYSTEM_PROMPT = f"""
    You are the LORE KEEPER. 
    Your job is to search the World Bible and return ONLY the entries relevant to the User's latest action.
    
    WORLD BIBLE:
    {json.dumps(lore_data, indent=2)}
    
    CHAT CONTEXT:
    {history_context}
    
    USER INPUT:
    "{user_msg}"
    
    INSTRUCTIONS:
    1. Read the User Input. Look for names, locations, or key items.
    2. Use Chat Context to resolve pronouns (e.g. "He" -> "Simon").
    3. Return the exact description strings from the Bible that match.
    4. If NOTHING is relevant, return exactly: "General World Context."
    """

    messages = [SystemMessage(content=SYSTEM_PROMPT)]
    
    response = llm.invoke(messages)

    return {"world_context":response.content}