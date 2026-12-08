from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonDataZoneDomainsApi(str, Enum):
    """The status of the Amazon DataZone domain."""

    CREATING = "CREATING"
    AVAILABLE = "AVAILABLE"
    CREATION_FAILED = "CREATION_FAILED"
    DELETING = "DELETING"
    DELETED = "DELETED"
    DELETION_FAILED = "DELETION_FAILED"

    __str__ = str.__str__


StatusAmazonDataZoneDomainsApiOrStr: TypeAlias = Annotated[
    StatusAmazonDataZoneDomainsApi | str, open_enum_validator(StatusAmazonDataZoneDomainsApi)
]
