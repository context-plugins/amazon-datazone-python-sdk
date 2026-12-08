from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeploymentMode(str, Enum):
    """The deployment mode of the environment."""

    ON_CREATE = "ON_CREATE"
    ON_DEMAND = "ON_DEMAND"

    __str__ = str.__str__


DeploymentModeOrStr: TypeAlias = Annotated[DeploymentMode | str, open_enum_validator(DeploymentMode)]
