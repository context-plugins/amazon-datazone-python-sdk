from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NotifyOn(str, Enum):
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    STOPPED = "STOPPED"
    QUEUED = "QUEUED"
    STARTING = "STARTING"
    RUNNING = "RUNNING"
    STOPPING = "STOPPING"

    __str__ = str.__str__


NotifyOnOrStr: TypeAlias = Annotated[NotifyOn | str, open_enum_validator(NotifyOn)]
