from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonDataZoneNotebookRunsApi(str, Enum):
    """The status of the notebook run."""

    QUEUED = "QUEUED"
    STARTING = "STARTING"
    RUNNING = "RUNNING"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonDataZoneNotebookRunsApiOrStr: TypeAlias = Annotated[
    StatusAmazonDataZoneNotebookRunsApi | str, open_enum_validator(StatusAmazonDataZoneNotebookRunsApi)
]
