from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonDataZoneEnvironmentsApi(str, Enum):
    """The status of this Amazon DataZone environment."""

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


StatusAmazonDataZoneEnvironmentsApiOrStr: TypeAlias = Annotated[
    StatusAmazonDataZoneEnvironmentsApi | str, open_enum_validator(StatusAmazonDataZoneEnvironmentsApi)
]
