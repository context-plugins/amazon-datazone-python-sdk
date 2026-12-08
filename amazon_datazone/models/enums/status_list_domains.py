from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListDomains(str, Enum):
    CREATING = "CREATING"
    AVAILABLE = "AVAILABLE"
    CREATION_FAILED = "CREATION_FAILED"
    DELETING = "DELETING"
    DELETED = "DELETED"
    DELETION_FAILED = "DELETION_FAILED"

    __str__ = str.__str__


StatusListDomainsOrStr: TypeAlias = Annotated[StatusListDomains | str, open_enum_validator(StatusListDomains)]
