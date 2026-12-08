from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListNotebooks(str, Enum):
    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"
    SYNC_IN_PROGRESS = "SYNC_IN_PROGRESS"
    SYNC_FAILED = "SYNC_FAILED"

    __str__ = str.__str__


StatusListNotebooksOrStr: TypeAlias = Annotated[StatusListNotebooks | str, open_enum_validator(StatusListNotebooks)]
