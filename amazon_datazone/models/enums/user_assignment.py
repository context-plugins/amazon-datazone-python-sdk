from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UserAssignment(str, Enum):
    """The single sign-on user assignment in Amazon DataZone."""

    AUTOMATIC = "AUTOMATIC"
    MANUAL = "MANUAL"

    __str__ = str.__str__


UserAssignmentOrStr: TypeAlias = Annotated[UserAssignment | str, open_enum_validator(UserAssignment)]
