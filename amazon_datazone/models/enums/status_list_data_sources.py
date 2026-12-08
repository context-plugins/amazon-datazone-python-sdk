from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListDataSources(str, Enum):
    CREATING = "CREATING"
    FAILED_CREATION = "FAILED_CREATION"
    READY = "READY"
    UPDATING = "UPDATING"
    FAILED_UPDATE = "FAILED_UPDATE"
    RUNNING = "RUNNING"
    DELETING = "DELETING"
    FAILED_DELETION = "FAILED_DELETION"

    __str__ = str.__str__


StatusListDataSourcesOrStr: TypeAlias = Annotated[
    StatusListDataSources | str, open_enum_validator(StatusListDataSources)
]
