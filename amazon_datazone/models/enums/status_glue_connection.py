from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGlueConnection(str, Enum):
    """The status of the Amazon Web Services Glue connection."""

    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"
    READY = "READY"
    UPDATING = "UPDATING"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusGlueConnectionOrStr: TypeAlias = Annotated[StatusGlueConnection | str, open_enum_validator(StatusGlueConnection)]
