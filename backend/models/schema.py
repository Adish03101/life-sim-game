from pydantic import BaseModel, Field
from typing import Dict, List, Any, Optional


class Character(BaseModel):
    name: str
    appearance: str
    personality: str

class MetricDefinition(BaseModel):
    name: str
    description: str

class LorePayload(BaseModel):
    scenario: str = Field(description="The world setting description")
    characters: List[Character]
    metric_definitions: List[MetricDefinition] = Field(description="The Rules")
    locations: List[str]

class UserRequest(BaseModel):
    session_id: str
    
    user_input: str
    
    story_name: str
    # 3. Game Setup (OPTIONAL - Only sent on the very first turn)
    world_lore: Optional[LorePayload] = None
    # only first turn so optional
    initial_metrics: Optional[Dict[str, int]] = None

class GameResponse(BaseModel):
    message: str
    current_metrics: Dict[str, int]
