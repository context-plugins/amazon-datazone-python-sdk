from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BlueprintCategoryV2DomainsEnvironmentBlueprintsRequest(str, Enum):
    """The category of the Amazon DataZone blueprint. The only valid value is TOOLING, which creates a blueprint that
    provisions the tooling resources of a project."""

    TOOLING = "TOOLING"

    __str__ = str.__str__


BlueprintCategoryV2DomainsEnvironmentBlueprintsRequestOrStr: TypeAlias = Annotated[
    BlueprintCategoryV2DomainsEnvironmentBlueprintsRequest | str,
    open_enum_validator(BlueprintCategoryV2DomainsEnvironmentBlueprintsRequest),
]
