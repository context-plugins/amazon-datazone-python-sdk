from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EntityTypeEnvironmentblueprintconfiguration(str, Enum):
    DOMAIN_UNIT = "DOMAIN_UNIT"
    ENVIRONMENT_BLUEPRINT_CONFIGURATION = "ENVIRONMENT_BLUEPRINT_CONFIGURATION"
    ENVIRONMENT_PROFILE = "ENVIRONMENT_PROFILE"
    ASSET_TYPE = "ASSET_TYPE"

    __str__ = str.__str__


EntityTypeEnvironmentblueprintconfigurationOrStr: TypeAlias = Annotated[
    EntityTypeEnvironmentblueprintconfiguration | str, open_enum_validator(EntityTypeEnvironmentblueprintconfiguration)
]
