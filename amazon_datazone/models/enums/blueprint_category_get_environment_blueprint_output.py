from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BlueprintCategoryGetEnvironmentBlueprintOutput(str, Enum):
    """The category of this Amazon DataZone blueprint. The only valid value is TOOLING, which indicates a blueprint that
    provisions the tooling resources of a project."""

    TOOLING = "TOOLING"

    __str__ = str.__str__


BlueprintCategoryGetEnvironmentBlueprintOutputOrStr: TypeAlias = Annotated[
    BlueprintCategoryGetEnvironmentBlueprintOutput | str,
    open_enum_validator(BlueprintCategoryGetEnvironmentBlueprintOutput),
]
