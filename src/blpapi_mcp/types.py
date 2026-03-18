
import json
import enum
import typing
from dataclasses import dataclass


class Transport(enum.Enum):
  SSE="sse"
  STDIO="stdio"

@dataclass
class StartupArgs:
  transport: Transport
  host: str
  port: int

  def __str__(self) -> str:
    return json.dumps({
      "transport": self.transport.value,
      "host": self.host,
      "port": self.port,
    })

BloombergKWArgs = typing.Union[None, typing.Dict[str, typing.Any]]
