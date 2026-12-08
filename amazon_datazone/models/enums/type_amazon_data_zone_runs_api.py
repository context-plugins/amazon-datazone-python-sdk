from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonDataZoneRunsApi(str, Enum):
    """The type of the data source run."""

    PRIORITIZED = "PRIORITIZED"
    SCHEDULED = "SCHEDULED"

    __str__ = str.__str__


TypeAmazonDataZoneRunsApiOrStr: TypeAlias = Annotated[
    TypeAmazonDataZoneRunsApi | str, open_enum_validator(TypeAmazonDataZoneRunsApi)
]
