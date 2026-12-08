from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EntityTypeAssetListing(str, Enum):
    ASSET = "ASSET"
    LISTING = "LISTING"

    __str__ = str.__str__


EntityTypeAssetListingOrStr: TypeAlias = Annotated[
    EntityTypeAssetListing | str, open_enum_validator(EntityTypeAssetListing)
]
