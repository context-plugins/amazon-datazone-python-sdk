from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateDataSourceOutput(str, Enum):
    """The status to be updated as part of the UpdateDataSource action."""

    CREATING = "CREATING"
    FAILED_CREATION = "FAILED_CREATION"
    READY = "READY"
    UPDATING = "UPDATING"
    FAILED_UPDATE = "FAILED_UPDATE"
    RUNNING = "RUNNING"
    DELETING = "DELETING"
    FAILED_DELETION = "FAILED_DELETION"

    __str__ = str.__str__


StatusUpdateDataSourceOutputOrStr: TypeAlias = Annotated[
    StatusUpdateDataSourceOutput | str, open_enum_validator(StatusUpdateDataSourceOutput)
]
