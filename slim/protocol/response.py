from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Any
import uuid

from slim.protocol.enums import MessageType


class SlimResponse(BaseModel):

    message_id: str = Field(default_factory=lambda: str(uuid.uuid4()))

    type: MessageType = MessageType.TASK_RESPONSE

    sender: str
    receiver: str

    result: Optional[Any] = None

    status: str = "success"

    timestamp: datetime = Field(default_factory=datetime.utcnow)