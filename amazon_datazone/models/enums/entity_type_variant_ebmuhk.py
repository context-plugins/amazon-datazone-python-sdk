from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EntityTypeVariantEbmuhk(str, Enum):
    ASSET = "ASSET"
    LISTING = "LISTING"

    __str__ = str.__str__


EntityTypeVariantEbmuhkOrStr: TypeAlias = Annotated[
    EntityTypeVariantEbmuhk | str, open_enum_validator(EntityTypeVariantEbmuhk)
]
