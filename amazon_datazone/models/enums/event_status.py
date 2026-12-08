from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventStatus(str, Enum):
    """The data lineage event status."""

    REQUESTED = "REQUESTED"
    PROCESSING = "PROCESSING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"

    __str__ = str.__str__


EventStatusOrStr: TypeAlias = Annotated[EventStatus | str, open_enum_validator(EventStatus)]
