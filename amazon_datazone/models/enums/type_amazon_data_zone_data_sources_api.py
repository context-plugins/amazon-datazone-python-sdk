from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonDataZoneDataSourcesApi(str, Enum):
    """The search filter explresison type."""

    INCLUDE = "INCLUDE"
    EXCLUDE = "EXCLUDE"

    __str__ = str.__str__


TypeAmazonDataZoneDataSourcesApiOrStr: TypeAlias = Annotated[
    TypeAmazonDataZoneDataSourcesApi | str, open_enum_validator(TypeAmazonDataZoneDataSourcesApi)
]
