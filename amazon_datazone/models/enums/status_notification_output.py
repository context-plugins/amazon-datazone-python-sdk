from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusNotificationOutput(str, Enum):
    """The status included in the notification."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusNotificationOutputOrStr: TypeAlias = Annotated[
    StatusNotificationOutput | str, open_enum_validator(StatusNotificationOutput)
]
