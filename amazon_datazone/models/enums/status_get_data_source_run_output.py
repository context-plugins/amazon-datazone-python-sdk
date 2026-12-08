from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetDataSourceRunOutput(str, Enum):
    """The status of this data source run."""

    REQUESTED = "REQUESTED"
    RUNNING = "RUNNING"
    FAILED = "FAILED"
    PARTIALLY_SUCCEEDED = "PARTIALLY_SUCCEEDED"
    SUCCESS = "SUCCESS"

    __str__ = str.__str__


StatusGetDataSourceRunOutputOrStr: TypeAlias = Annotated[
    StatusGetDataSourceRunOutput | str, open_enum_validator(StatusGetDataSourceRunOutput)
]
