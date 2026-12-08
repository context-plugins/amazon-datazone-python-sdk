from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BlueprintCategory(str, Enum):
    """The category of the Amazon DataZone blueprint. The only valid value is TOOLING, which indicates a blueprint that
    provisions the tooling resources of a project."""

    TOOLING = "TOOLING"

    __str__ = str.__str__


BlueprintCategoryOrStr: TypeAlias = Annotated[BlueprintCategory | str, open_enum_validator(BlueprintCategory)]
