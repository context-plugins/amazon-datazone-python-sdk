from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStartNotebookImportOutput(str, Enum):
    """The status of the notebook import."""

    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"
    SYNC_IN_PROGRESS = "SYNC_IN_PROGRESS"
    SYNC_FAILED = "SYNC_FAILED"

    __str__ = str.__str__


StatusStartNotebookImportOutputOrStr: TypeAlias = Annotated[
    StatusStartNotebookImportOutput | str, open_enum_validator(StatusStartNotebookImportOutput)
]
