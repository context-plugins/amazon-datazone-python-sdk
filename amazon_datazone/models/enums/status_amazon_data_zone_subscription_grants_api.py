from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonDataZoneSubscriptionGrantsApi(str, Enum):
    """The status of the subscription grant."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    GRANT_FAILED = "GRANT_FAILED"
    REVOKE_FAILED = "REVOKE_FAILED"
    GRANT_AND_REVOKE_FAILED = "GRANT_AND_REVOKE_FAILED"
    COMPLETED = "COMPLETED"
    INACCESSIBLE = "INACCESSIBLE"

    __str__ = str.__str__


StatusAmazonDataZoneSubscriptionGrantsApiOrStr: TypeAlias = Annotated[
    StatusAmazonDataZoneSubscriptionGrantsApi | str, open_enum_validator(StatusAmazonDataZoneSubscriptionGrantsApi)
]
