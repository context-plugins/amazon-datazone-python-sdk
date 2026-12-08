from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OverallDeploymentStatus(str, Enum):
    """The overall deployment status of the environment."""

    PENDING_DEPLOYMENT = "PENDING_DEPLOYMENT"
    IN_PROGRESS = "IN_PROGRESS"
    SUCCESSFUL = "SUCCESSFUL"
    FAILED_VALIDATION = "FAILED_VALIDATION"
    FAILED_DEPLOYMENT = "FAILED_DEPLOYMENT"

    __str__ = str.__str__


OverallDeploymentStatusOrStr: TypeAlias = Annotated[
    OverallDeploymentStatus | str, open_enum_validator(OverallDeploymentStatus)
]
