from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGitPropertiesOutput(str, Enum):
    """The status of the Git connection."""

    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"
    READY = "READY"
    UPDATING = "UPDATING"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusGitPropertiesOutputOrStr: TypeAlias = Annotated[
    StatusGitPropertiesOutput | str, open_enum_validator(StatusGitPropertiesOutput)
]
