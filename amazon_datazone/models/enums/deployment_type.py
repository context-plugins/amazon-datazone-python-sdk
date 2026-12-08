from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeploymentType(str, Enum):
    """The type of the last deployment of the environment."""

    CREATE = "CREATE"
    UPDATE = "UPDATE"
    DELETE = "DELETE"

    __str__ = str.__str__


DeploymentTypeOrStr: TypeAlias = Annotated[DeploymentType | str, open_enum_validator(DeploymentType)]
