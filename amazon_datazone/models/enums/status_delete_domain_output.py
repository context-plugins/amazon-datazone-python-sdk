from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteDomainOutput(str, Enum):
    """The status of the domain."""

    CREATING = "CREATING"
    AVAILABLE = "AVAILABLE"
    CREATION_FAILED = "CREATION_FAILED"
    DELETING = "DELETING"
    DELETED = "DELETED"
    DELETION_FAILED = "DELETION_FAILED"

    __str__ = str.__str__


StatusDeleteDomainOutputOrStr: TypeAlias = Annotated[
    StatusDeleteDomainOutput | str, open_enum_validator(StatusDeleteDomainOutput)
]
