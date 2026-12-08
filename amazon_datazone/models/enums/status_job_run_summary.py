from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusJobRunSummary(str, Enum):
    """The status of a job run."""

    SCHEDULED = "SCHEDULED"
    IN_PROGRESS = "IN_PROGRESS"
    SUCCESS = "SUCCESS"
    PARTIALLY_SUCCEEDED = "PARTIALLY_SUCCEEDED"
    FAILED = "FAILED"
    ABORTED = "ABORTED"
    TIMED_OUT = "TIMED_OUT"
    CANCELED = "CANCELED"

    __str__ = str.__str__


StatusJobRunSummaryOrStr: TypeAlias = Annotated[StatusJobRunSummary | str, open_enum_validator(StatusJobRunSummary)]
