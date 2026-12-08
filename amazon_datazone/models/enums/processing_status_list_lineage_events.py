from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProcessingStatusListLineageEvents(str, Enum):
    REQUESTED = "REQUESTED"
    PROCESSING = "PROCESSING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"

    __str__ = str.__str__


ProcessingStatusListLineageEventsOrStr: TypeAlias = Annotated[
    ProcessingStatusListLineageEvents | str, open_enum_validator(ProcessingStatusListLineageEvents)
]
