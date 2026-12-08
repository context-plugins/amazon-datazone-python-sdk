from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetDomainOutput(str, Enum):
    """The status of the specified Amazon DataZone domain."""

    CREATING = "CREATING"
    AVAILABLE = "AVAILABLE"
    CREATION_FAILED = "CREATION_FAILED"
    DELETING = "DELETING"
    DELETED = "DELETED"
    DELETION_FAILED = "DELETION_FAILED"

    __str__ = str.__str__


StatusGetDomainOutputOrStr: TypeAlias = Annotated[
    StatusGetDomainOutput | str, open_enum_validator(StatusGetDomainOutput)
]
