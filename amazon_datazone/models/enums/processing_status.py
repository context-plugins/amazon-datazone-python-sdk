from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProcessingStatus(str, Enum):
    """The progressing status of the lineage event."""

    REQUESTED = "REQUESTED"
    PROCESSING = "PROCESSING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"

    __str__ = str.__str__


ProcessingStatusOrStr: TypeAlias = Annotated[ProcessingStatus | str, open_enum_validator(ProcessingStatus)]
