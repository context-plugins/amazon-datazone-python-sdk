from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonDataZoneDataExportConfigurationApi(str, Enum):
    """The status of the data export configuration."""

    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonDataZoneDataExportConfigurationApiOrStr: TypeAlias = Annotated[
    StatusAmazonDataZoneDataExportConfigurationApi | str,
    open_enum_validator(StatusAmazonDataZoneDataExportConfigurationApi),
]
