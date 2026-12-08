from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LastRunStatusUpdateDataSourceOutput(str, Enum):
    """The last run status of the data source."""

    REQUESTED = "REQUESTED"
    RUNNING = "RUNNING"
    FAILED = "FAILED"
    PARTIALLY_SUCCEEDED = "PARTIALLY_SUCCEEDED"
    SUCCESS = "SUCCESS"

    __str__ = str.__str__


LastRunStatusUpdateDataSourceOutputOrStr: TypeAlias = Annotated[
    LastRunStatusUpdateDataSourceOutput | str, open_enum_validator(LastRunStatusUpdateDataSourceOutput)
]
