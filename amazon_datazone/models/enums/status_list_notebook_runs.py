from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListNotebookRuns(str, Enum):
    QUEUED = "QUEUED"
    STARTING = "STARTING"
    RUNNING = "RUNNING"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusListNotebookRunsOrStr: TypeAlias = Annotated[
    StatusListNotebookRuns | str, open_enum_validator(StatusListNotebookRuns)
]
