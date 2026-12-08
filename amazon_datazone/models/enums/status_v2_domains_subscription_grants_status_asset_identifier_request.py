from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusV2DomainsSubscriptionGrantsStatusAssetIdentifierRequest(str, Enum):
    """The status to be updated as part of the UpdateSubscriptionGrantStatus action."""

    GRANT_PENDING = "GRANT_PENDING"
    REVOKE_PENDING = "REVOKE_PENDING"
    GRANT_IN_PROGRESS = "GRANT_IN_PROGRESS"
    REVOKE_IN_PROGRESS = "REVOKE_IN_PROGRESS"
    GRANTED = "GRANTED"
    REVOKED = "REVOKED"
    GRANT_FAILED = "GRANT_FAILED"
    REVOKE_FAILED = "REVOKE_FAILED"

    __str__ = str.__str__


StatusV2DomainsSubscriptionGrantsStatusAssetIdentifierRequestOrStr: TypeAlias = Annotated[
    StatusV2DomainsSubscriptionGrantsStatusAssetIdentifierRequest | str,
    open_enum_validator(StatusV2DomainsSubscriptionGrantsStatusAssetIdentifierRequest),
]
