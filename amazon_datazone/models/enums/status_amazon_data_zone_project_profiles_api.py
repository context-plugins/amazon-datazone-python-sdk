from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonDataZoneProjectProfilesApi(str, Enum):
    """Project profile status."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusAmazonDataZoneProjectProfilesApiOrStr: TypeAlias = Annotated[
    StatusAmazonDataZoneProjectProfilesApi | str, open_enum_validator(StatusAmazonDataZoneProjectProfilesApi)
]
