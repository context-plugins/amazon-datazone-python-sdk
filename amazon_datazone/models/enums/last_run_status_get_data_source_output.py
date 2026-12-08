from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LastRunStatusGetDataSourceOutput(str, Enum):
    """The status of the last run of the data source."""

    REQUESTED = "REQUESTED"
    RUNNING = "RUNNING"
    FAILED = "FAILED"
    PARTIALLY_SUCCEEDED = "PARTIALLY_SUCCEEDED"
    SUCCESS = "SUCCESS"

    __str__ = str.__str__


LastRunStatusGetDataSourceOutputOrStr: TypeAlias = Annotated[
    LastRunStatusGetDataSourceOutput | str, open_enum_validator(LastRunStatusGetDataSourceOutput)
]
