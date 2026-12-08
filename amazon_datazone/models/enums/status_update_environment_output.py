from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateEnvironmentOutput(str, Enum):
    """The status to be updated as part of the UpdateEnvironment action."""

    ACTIVE = "ACTIVE"
    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"
    VALIDATION_FAILED = "VALIDATION_FAILED"
    SUSPENDED = "SUSPENDED"
    DISABLED = "DISABLED"
    EXPIRED = "EXPIRED"
    DELETED = "DELETED"
    INACCESSIBLE = "INACCESSIBLE"

    __str__ = str.__str__


StatusUpdateEnvironmentOutputOrStr: TypeAlias = Annotated[
    StatusUpdateEnvironmentOutput | str, open_enum_validator(StatusUpdateEnvironmentOutput)
]
