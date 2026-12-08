from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListAssetFilters(str, Enum):
    VALID = "VALID"
    INVALID = "INVALID"

    __str__ = str.__str__


StatusListAssetFiltersOrStr: TypeAlias = Annotated[
    StatusListAssetFilters | str, open_enum_validator(StatusListAssetFilters)
]
