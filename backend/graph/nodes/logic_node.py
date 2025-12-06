from backend.graph.state import AgentState
from backend.ai_services import llm
from langchain_core.messages import SystemMessage
import json

def logic_node(state: AgentState):

    current_metrics = state.get('current_metrics',{})
    recent_history = [f"{msg.type}: {msg.content}" for msg in state["messages"][-3:]]
    user_msg = state['user_input']


    SYSTEM_PROMPT = f"""
        You are a Real-Time Metric Adjustment Engine.
        Your job is to update the scoring metrics based on the latest interaction.

        ### 1. CURRENT METRIC STATE:
        {json.dumps(current_metrics, indent=2)}

        ### 2. RECENT CONVERSATION CONTEXT:
        {json.dumps(recent_history, indent=2)}

        ### 3. USER INPUT:
        "{user_msg}"


        ### 4. INSTRUCTIONS:
        - Analyze the "RECENT CONVERSATION CONTEXT" to see how the user's intent or satisfaction has shifted.
        - Determine the **DELTA** (change) for the metrics.
        - Return a JSON object with an "updates" key.
        - Values must be **Integers**:
        - **Positive (+1 to +5):** Increase the score (e.g., user is more clear, more interested).
        - **Negative (-1 to -5):** Decrease the score (e.g., user is confused, angry).
        - **0:** No change.
        - You typically update existing keys from "CURRENT METRIC STATE", but you may add a new key if a strictly new behavior is observed.

        ### 5. STRICT OUTPUT FORMAT (JSON ONLY):
        {{
            "updates": {{
                "metric_name": integer_value,
                "another_metric": integer_value
            }}
        }}

    """
    messages = [SystemMessage(content=SYSTEM_PROMPT)]
    
    response = llm.invoke(messages)
    try:
        # 1. Clean & Parse
        clean_text = response.content.replace("```json", "").replace("```", "").strip()
        result_data = json.loads(clean_text)
        
        # 2. Apply Updates (Accumulation Logic)
        new_metrics = current_metrics.copy()
        
        # We loop through the "updates" key from the LLM
        for key, value in result_data.get("updates", {}).items():
            current_val = new_metrics.get(key, 0)
            
            # Safety: Ensure we are adding numbers, even if LLM sends strings like "5"
            new_metrics[key] = current_val + int(value)
                    
        # 3. Return the Manual Merge
        return {"current_metrics": new_metrics}

    except ValueError:
        print(f"Math Error: LLM returned a non-number value for a metric.")
        return {} # Safe fail
    except Exception as e:
        print(f"Logic Parsing Error: {e}")
        return {}