from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonDataZoneListingsApi(str, Enum):
    """Specifies the status of the listing."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusAmazonDataZoneListingsApiOrStr: TypeAlias = Annotated[
    StatusAmazonDataZoneListingsApi | str, open_enum_validator(StatusAmazonDataZoneListingsApi)
]
