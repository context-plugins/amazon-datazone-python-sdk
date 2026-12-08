from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRedshiftPropertiesOutput(str, Enum):
    """The status in the Amazon Redshift properties."""

    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"
    READY = "READY"
    UPDATING = "UPDATING"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusRedshiftPropertiesOutputOrStr: TypeAlias = Annotated[
    StatusRedshiftPropertiesOutput | str, open_enum_validator(StatusRedshiftPropertiesOutput)
]
