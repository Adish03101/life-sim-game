from backend.graph.workflow import app # Import your compiled app
from langchain_core.messages import HumanMessage

# --- 1. MOCK FRONTEND DATA ---
# This is what your user would input in the UI
mock_lore = {
    "info": "A dark fantasy village.",
    "characters": [
        {
            "name": "Grom", 
            "role": "Shopkeeper", 
            "personality": "Greedy, hates thieves", 
            "appearance": "Wears a red scarf"
        }
    ],
    "locations": ["Grom's Shop"],
    # THE RULES (Critical for Logic Node)
    "metric_definitions": [
        {"name": "Trust", "description": "Gained by buying items, lost by stealing or insulting."},
        {"name": "Gold", "description": "Currency."}
    ]
}

# Initial Scores
initial_metrics = {"Trust": 50, "Gold": 10}

# The User's Action
user_input = "I spit on Grom's floor and try to steal a potion."

# --- 2. RUN THE SIMULATION ---
print(f"User Action: {user_input}")
print(f"Starting Metrics: {initial_metrics}")
print("-" * 30)

inputs = {
    "messages": [HumanMessage(content=user_input)],
    "user_input": user_input, # Helper for nodes
    "world_lore": mock_lore,
    "current_metrics": initial_metrics,
    "summary": "The game has just started."
}

# Run the graph
result = app.invoke(inputs)

# --- 3. ANALYZE RESULTS ---
print("\n" + "-" * 30)
print("FINAL RESULTS")
print("-" * 30)

# Check Logic
print(f"New Metrics: {result['current_metrics']}")
# EXPECTATION: Trust should decrease (Logic Node working)

# Check Story
last_msg = result['messages'][-1].content
print(f"\nNarrator Output:\n{last_msg}")
# EXPECTATION: Grom should react angrily (Narrator read the context + metrics)