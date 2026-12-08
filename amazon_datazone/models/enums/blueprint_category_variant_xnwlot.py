from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BlueprintCategoryVariantXnwlot(str, Enum):
    """The category of the environment blueprint. The only valid value is TOOLING."""

    TOOLING = "TOOLING"

    __str__ = str.__str__


BlueprintCategoryVariantXnwlotOrStr: TypeAlias = Annotated[
    BlueprintCategoryVariantXnwlot | str, open_enum_validator(BlueprintCategoryVariantXnwlot)
]
