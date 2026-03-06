from slim.protocol.message import SlimMessage
from slim.protocol.enums import MessageType

msg = SlimMessage(
    type=MessageType.TASK_REQUEST,
    sender="agent_a",
    receiver="agent_b",
    content="calculate 25*16"
)

print(msg.model_dump())