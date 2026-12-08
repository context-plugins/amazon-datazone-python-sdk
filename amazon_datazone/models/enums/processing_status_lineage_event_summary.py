from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProcessingStatusLineageEventSummary(str, Enum):
    """The processing status of the data lineage event."""

    REQUESTED = "REQUESTED"
    PROCESSING = "PROCESSING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"

    __str__ = str.__str__


ProcessingStatusLineageEventSummaryOrStr: TypeAlias = Annotated[
    ProcessingStatusLineageEventSummary | str, open_enum_validator(ProcessingStatusLineageEventSummary)
]
