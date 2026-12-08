from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeListNotifications(str, Enum):
    TASK = "TASK"
    EVENT = "EVENT"

    __str__ = str.__str__


TypeListNotificationsOrStr: TypeAlias = Annotated[
    TypeListNotifications | str, open_enum_validator(TypeListNotifications)
]
