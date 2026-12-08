from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonDataZoneOperationsApi(str, Enum):
    """The type of this data source run."""

    PRIORITIZED = "PRIORITIZED"
    SCHEDULED = "SCHEDULED"

    __str__ = str.__str__


TypeAmazonDataZoneOperationsApiOrStr: TypeAlias = Annotated[
    TypeAmazonDataZoneOperationsApi | str, open_enum_validator(TypeAmazonDataZoneOperationsApi)
]
