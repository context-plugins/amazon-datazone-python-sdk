from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonDataZoneFiltersApi(str, Enum):
    """The status of the asset filter."""

    VALID = "VALID"
    INVALID = "INVALID"

    __str__ = str.__str__


StatusAmazonDataZoneFiltersApiOrStr: TypeAlias = Annotated[
    StatusAmazonDataZoneFiltersApi | str, open_enum_validator(StatusAmazonDataZoneFiltersApi)
]
