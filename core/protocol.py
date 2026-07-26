import uuid
from typing import Any, Dict, Optional
from pydantic import BaseModel, Field

class AgentMessage(BaseModel):
    trace_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    sender: str
    target: str
    action: str
    payload: Dict[str, Any]
    error: Optional[str] = None