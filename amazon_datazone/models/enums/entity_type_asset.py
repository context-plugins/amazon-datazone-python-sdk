from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EntityTypeAsset(str, Enum):
    ASSET = "ASSET"

    __str__ = str.__str__


EntityTypeAssetOrStr: TypeAlias = Annotated[EntityTypeAsset | str, open_enum_validator(EntityTypeAsset)]
