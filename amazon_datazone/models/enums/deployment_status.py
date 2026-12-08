from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeploymentStatus(str, Enum):
    """The status of the last deployment of the environment."""

    IN_PROGRESS = "IN_PROGRESS"
    SUCCESSFUL = "SUCCESSFUL"
    FAILED = "FAILED"
    PENDING_DEPLOYMENT = "PENDING_DEPLOYMENT"

    __str__ = str.__str__


DeploymentStatusOrStr: TypeAlias = Annotated[DeploymentStatus | str, open_enum_validator(DeploymentStatus)]
