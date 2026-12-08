from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskStatus(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


TaskStatusOrStr: TypeAlias = Annotated[TaskStatus | str, open_enum_validator(TaskStatus)]
