from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Dict, Any
import uuid

from slim.protocol.enums import MessageType


class SlimMessage(BaseModel):

    message_id: str = Field(default_factory=lambda: str(uuid.uuid4()))

    type: MessageType

    sender: str
    receiver: Optional[str] = None

    content: Any

    metadata: Optional[Dict[str, Any]] = {}

    timestamp: datetime = Field(default_factory=datetime.utcnow)