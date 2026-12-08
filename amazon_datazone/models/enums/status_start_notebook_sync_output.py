from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStartNotebookSyncOutput(str, Enum):
    """The status of the notebook sync."""

    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"
    SYNC_IN_PROGRESS = "SYNC_IN_PROGRESS"
    SYNC_FAILED = "SYNC_FAILED"

    __str__ = str.__str__


StatusStartNotebookSyncOutputOrStr: TypeAlias = Annotated[
    StatusStartNotebookSyncOutput | str, open_enum_validator(StatusStartNotebookSyncOutput)
]
