from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusS3PropertiesOutput(str, Enum):
    """The status of the Amazon S3 connection."""

    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"
    READY = "READY"
    UPDATING = "UPDATING"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusS3PropertiesOutputOrStr: TypeAlias = Annotated[
    StatusS3PropertiesOutput | str, open_enum_validator(StatusS3PropertiesOutput)
]
