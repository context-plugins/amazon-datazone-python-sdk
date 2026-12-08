from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProjectStatusVariantUyysya(str, Enum):
    """The status of the project."""

    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"
    UPDATING = "UPDATING"
    UPDATE_FAILED = "UPDATE_FAILED"
    MOVING = "MOVING"

    __str__ = str.__str__


ProjectStatusVariantUyysyaOrStr: TypeAlias = Annotated[
    ProjectStatusVariantUyysya | str, open_enum_validator(ProjectStatusVariantUyysya)
]
