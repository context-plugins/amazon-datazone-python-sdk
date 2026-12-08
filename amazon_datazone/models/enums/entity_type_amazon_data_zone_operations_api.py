from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EntityTypeAmazonDataZoneOperationsApi(str, Enum):
    DOMAIN_UNIT = "DOMAIN_UNIT"

    __str__ = str.__str__


EntityTypeAmazonDataZoneOperationsApiOrStr: TypeAlias = Annotated[
    EntityTypeAmazonDataZoneOperationsApi | str, open_enum_validator(EntityTypeAmazonDataZoneOperationsApi)
]
