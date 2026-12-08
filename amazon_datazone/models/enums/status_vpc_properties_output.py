from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVpcPropertiesOutput(str, Enum):
    """The status of the VPC connection."""

    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"
    READY = "READY"
    UPDATING = "UPDATING"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusVpcPropertiesOutputOrStr: TypeAlias = Annotated[
    StatusVpcPropertiesOutput | str, open_enum_validator(StatusVpcPropertiesOutput)
]
