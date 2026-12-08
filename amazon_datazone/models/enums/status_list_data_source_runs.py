from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListDataSourceRuns(str, Enum):
    REQUESTED = "REQUESTED"
    RUNNING = "RUNNING"
    FAILED = "FAILED"
    PARTIALLY_SUCCEEDED = "PARTIALLY_SUCCEEDED"
    SUCCESS = "SUCCESS"

    __str__ = str.__str__


StatusListDataSourceRunsOrStr: TypeAlias = Annotated[
    StatusListDataSourceRuns | str, open_enum_validator(StatusListDataSourceRuns)
]
