from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonDataZoneGroupProfilesApi(str, Enum):
    """The status of the group profile."""

    ASSIGNED = "ASSIGNED"
    NOT_ASSIGNED = "NOT_ASSIGNED"

    __str__ = str.__str__


StatusAmazonDataZoneGroupProfilesApiOrStr: TypeAlias = Annotated[
    StatusAmazonDataZoneGroupProfilesApi | str, open_enum_validator(StatusAmazonDataZoneGroupProfilesApi)
]
