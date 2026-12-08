from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BlueprintCategoryV2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprint(str, Enum):
    """The category to update. The only valid value is TOOLING."""

    TOOLING = "TOOLING"

    __str__ = str.__str__


BlueprintCategoryV2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprintOrStr: TypeAlias = Annotated[
    BlueprintCategoryV2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprint | str,
    open_enum_validator(BlueprintCategoryV2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprint),
]
