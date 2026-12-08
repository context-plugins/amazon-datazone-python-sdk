from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListJobRuns(str, Enum):
    SCHEDULED = "SCHEDULED"
    IN_PROGRESS = "IN_PROGRESS"
    SUCCESS = "SUCCESS"
    PARTIALLY_SUCCEEDED = "PARTIALLY_SUCCEEDED"
    FAILED = "FAILED"
    ABORTED = "ABORTED"
    TIMED_OUT = "TIMED_OUT"
    CANCELED = "CANCELED"

    __str__ = str.__str__


StatusListJobRunsOrStr: TypeAlias = Annotated[StatusListJobRuns | str, open_enum_validator(StatusListJobRuns)]
