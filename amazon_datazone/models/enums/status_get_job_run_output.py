from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetJobRunOutput(str, Enum):
    """The status of the job run."""

    SCHEDULED = "SCHEDULED"
    IN_PROGRESS = "IN_PROGRESS"
    SUCCESS = "SUCCESS"
    PARTIALLY_SUCCEEDED = "PARTIALLY_SUCCEEDED"
    FAILED = "FAILED"
    ABORTED = "ABORTED"
    TIMED_OUT = "TIMED_OUT"
    CANCELED = "CANCELED"

    __str__ = str.__str__


StatusGetJobRunOutputOrStr: TypeAlias = Annotated[
    StatusGetJobRunOutput | str, open_enum_validator(StatusGetJobRunOutput)
]
