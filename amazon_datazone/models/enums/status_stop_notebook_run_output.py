from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStopNotebookRunOutput(str, Enum):
    """The status of the notebook run."""

    QUEUED = "QUEUED"
    STARTING = "STARTING"
    RUNNING = "RUNNING"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusStopNotebookRunOutputOrStr: TypeAlias = Annotated[
    StatusStopNotebookRunOutput | str, open_enum_validator(StatusStopNotebookRunOutput)
]
