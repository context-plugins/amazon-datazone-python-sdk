from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonDataZoneRunsApi(str, Enum):
    """The status of the data source run."""

    REQUESTED = "REQUESTED"
    RUNNING = "RUNNING"
    FAILED = "FAILED"
    PARTIALLY_SUCCEEDED = "PARTIALLY_SUCCEEDED"
    SUCCESS = "SUCCESS"

    __str__ = str.__str__


StatusAmazonDataZoneRunsApiOrStr: TypeAlias = Annotated[
    StatusAmazonDataZoneRunsApi | str, open_enum_validator(StatusAmazonDataZoneRunsApi)
]
