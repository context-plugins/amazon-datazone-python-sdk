from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonDataZoneDataSourcesApi(str, Enum):
    """The status of the data source."""

    CREATING = "CREATING"
    FAILED_CREATION = "FAILED_CREATION"
    READY = "READY"
    UPDATING = "UPDATING"
    FAILED_UPDATE = "FAILED_UPDATE"
    RUNNING = "RUNNING"
    DELETING = "DELETING"
    FAILED_DELETION = "FAILED_DELETION"

    __str__ = str.__str__


StatusAmazonDataZoneDataSourcesApiOrStr: TypeAlias = Annotated[
    StatusAmazonDataZoneDataSourcesApi | str, open_enum_validator(StatusAmazonDataZoneDataSourcesApi)
]
