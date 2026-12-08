from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSnowflakePropertiesOutput(str, Enum):
    """The status of the Snowflake connection."""

    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"
    READY = "READY"
    UPDATING = "UPDATING"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusSnowflakePropertiesOutputOrStr: TypeAlias = Annotated[
    StatusSnowflakePropertiesOutput | str, open_enum_validator(StatusSnowflakePropertiesOutput)
]
