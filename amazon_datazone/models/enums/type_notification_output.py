from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeNotificationOutput(str, Enum):
    """The type of the notification."""

    TASK = "TASK"
    EVENT = "EVENT"

    __str__ = str.__str__


TypeNotificationOutputOrStr: TypeAlias = Annotated[
    TypeNotificationOutput | str, open_enum_validator(TypeNotificationOutput)
]
