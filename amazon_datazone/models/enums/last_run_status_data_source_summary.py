from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LastRunStatusDataSourceSummary(str, Enum):
    """The status of the last data source run."""

    REQUESTED = "REQUESTED"
    RUNNING = "RUNNING"
    FAILED = "FAILED"
    PARTIALLY_SUCCEEDED = "PARTIALLY_SUCCEEDED"
    SUCCESS = "SUCCESS"

    __str__ = str.__str__


LastRunStatusDataSourceSummaryOrStr: TypeAlias = Annotated[
    LastRunStatusDataSourceSummary | str, open_enum_validator(LastRunStatusDataSourceSummary)
]
